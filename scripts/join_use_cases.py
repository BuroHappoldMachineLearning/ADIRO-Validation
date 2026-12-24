# /// script
# requires-python = ">=3.11"
# dependencies = ["rdflib==7.6.0"]
# ///
# pyright: strict
"""Join the UC-01 drawing numbers, titles and scales to the UC-03 graphs, and write the result to integrated/data.

UC-03 is the base. What it records of these three fields for a sheet, with the assertions behind them, is replaced by
what UC-01 records, so that each sheet has one record of each. The initial discipline and content type of the LCAD layouts
are added to both states. A person's corrections of layout scales, and review of the disciplines and content types, are
then applied to the after-review graphs. The snapshots in UC-01/data and UC-03/data are only read."""

import csv
from pathlib import Path

from rdflib import RDF, RDFS, XSD, Graph, Literal, Namespace, URIRef

ROOT = Path(__file__).resolve().parents[1]
MAPPING = ROOT / "UC-01/review/uc03-identifier-mapping.csv"
SCALE_REVIEW = ROOT / "integrated/review/layout-scale-review.csv"
UC03 = Namespace("https://example.org/uc03#")
REVIEWER = UC03["agent/layout-scale-reviewer"]
CLASS_REVIEW = ROOT / "integrated/review/layout-class-review.csv"
CLASS_AGENT = UC03["agent/layout-class-proposer"]
CLASS_STEP = UC03["step/layout-class-proposal"]
CLASS_REVIEWER = UC03["agent/layout-class-reviewer"]
ADMETA = Namespace("https://w3id.org/adiro/adiro_drawing_metadata#")
ADPROV = Namespace("https://w3id.org/adiro/adiro_provenance#")
ADCORE = Namespace("https://w3id.org/adiro/adiro_discipline_core#")
PROV = Namespace("http://www.w3.org/ns/prov#")
# The assertion kind of each joined field, and the property of the sheet that holds its accepted value.
FIELDS = {
    ADMETA.DrawingNumberField: ADMETA.drawingIdentifier,
    ADMETA.DrawingTitleField: ADMETA.drawingTitle,
    ADMETA.ScaleField: ADMETA.drawingScale,
}
PREFIXES = {
    "adcore": str(ADCORE),
    "adgeom": "https://w3id.org/adiro/adiro_geometry#",
    "admeta": str(ADMETA),
    "adprov": str(ADPROV),
    "adsym": "https://w3id.org/adiro/adiro_drawing_symbology#",
}


def field_assertions(graph: Graph, sheet: URIRef) -> list[URIRef]:
    return [a for a in graph.subjects(ADPROV.assertedAbout, sheet)
            if isinstance(a, URIRef) and any(k in FIELDS for k in graph.objects(a, ADPROV.hasAssertionKind))]


def join(uc01: Graph, uc03: Graph, sheets: dict[URIRef, URIRef]) -> None:
    """Change the UC-03 graph in place. `sheets` maps each UC-01 sheet to its UC-03 sheet."""
    if set(sheets.values()) != set(uc03.subjects(RDF.type, ADMETA.DrawingSheet)):
        raise SystemExit("The mapping does not cover the UC-03 sheets.")
    if set(sheets) != set(uc01.subjects(RDF.type, ADMETA.DrawingSheet)):
        raise SystemExit("The mapping does not cover the UC-01 sheets.")
    for source, target in sheets.items():
        for field in FIELDS.values():
            uc03.remove((target, field, None))
        for assertion in field_assertions(uc03, target):
            if (None, None, assertion) in uc03:
                raise SystemExit(f"Still referenced, so it cannot be replaced: {assertion}")
            uc03.remove((assertion, None, None))
        for field in FIELDS.values():
            for value in uc01.objects(source, field):
                uc03.add((target, field, value))
        for assertion in field_assertions(uc01, source):
            for predicate, value in uc01.predicate_objects(assertion):
                uc03.add((assertion, predicate, target if value == source else value))
            for agent in uc01.objects(assertion, ADPROV.acceptedBy):
                for kind in uc01.objects(agent, RDF.type):
                    uc03.add((agent, RDF.type, kind))
    # hasLayout is a sub-property of contains. The UC-01 scale questions read contains and run without inference.
    for sheet, layout in list(uc03.subject_objects(ADMETA.hasLayout)):
        uc03.add((sheet, ADMETA.contains, layout))


def correct_scales(graph: Graph, rows: list[dict[str, str]]) -> None:
    """Record each decision as an assertion accepted by a person. It supersedes the reading, which stays in the graph."""
    for row in rows:
        layout, reviewed = UC03[f"layout/{row['layout_key']}"], URIRef(row["reviewed_assertion"])
        read = Literal(row["value_read"])
        if ((layout, ADMETA.layoutScale, read) not in graph or (reviewed, ADPROV.hasLiteralValue, read) not in graph
                or (reviewed, ADPROV.assertedAbout, layout) not in graph):
            raise SystemExit(f"The review does not match the graph: {row['layout_key']}")
        decision = UC03[f"a/layoutscale-review/{row['layout_key']}"]
        graph.remove((layout, ADMETA.layoutScale, read))
        graph.add((REVIEWER, RDF.type, ADPROV.Person))
        graph.add((decision, RDF.type, ADPROV.Assertion))
        graph.add((decision, ADPROV.assertedAbout, layout))
        graph.add((decision, ADPROV.hasAssertionKind, ADMETA.LayoutScaleField))
        graph.add((decision, ADPROV.hasAcceptance, ADPROV.Accepted))
        graph.add((decision, ADPROV.acceptedBy, REVIEWER))
        graph.add((decision, ADPROV.acceptedAt, Literal(row["accepted_at"], datatype=XSD.dateTime)))
        graph.add((decision, ADPROV.supersedes, reviewed))
        graph.add((decision, RDFS.comment, Literal(row["note"])))
        if row["decision"] == "correct":
            value = Literal(row["accepted_value"])
            graph.add((layout, ADMETA.layoutScale, value))
            graph.add((decision, ADPROV.hasLiteralValue, value))
            for mention in graph.objects(reviewed, ADPROV.hasSource):
                graph.add((decision, ADPROV.hasSource, mention))
        elif row["decision"] == "not_printed":
            graph.add((decision, ADPROV.hasOutcome, ADPROV.NotPrinted))
        else:
            raise SystemExit(f"Unknown decision: {row['decision']}")


def classify(graph: Graph, rows: list[dict[str, str]], reviewed: bool) -> None:
    """Record the discipline and content type of each layout as assertions of a detected type.

    The initial value is Pending. The review decision supersedes it, and only an accepted class becomes a type."""
    for row in rows:
        layout = UC03[f"layout/{row['layout_key']}"]
        if (layout, RDF.type, ADMETA.Layout) not in graph:
            raise SystemExit(f"The review names a layout the graph does not have: {row['layout_key']}")
        graph.add((CLASS_AGENT, RDF.type, PROV.SoftwareAgent))
        graph.add((CLASS_STEP, RDF.type, ADPROV.InferenceMeta))
        graph.add((CLASS_STEP, ADPROV.inferredBy, CLASS_AGENT))
        for field, link, classes in (("discipline", ADCORE.hasDiscipline, ADCORE), ("content_type", ADMETA.hasProperty, ADMETA)):
            name = field.replace("_", "-")
            entity = UC03[f"{name}/{row['layout_key']}"]
            initial = UC03[f"a/{name}-initial/{row['layout_key']}"]
            graph.add((layout, link, entity))
            graph.add((entity, RDF.type, ADPROV.InferredEntity))
            add_type_assertion(graph, initial, entity, classes, row[f"initial_{field}"])
            graph.add((initial, ADPROV.hasAcceptance, ADPROV.Pending))
            graph.add((initial, ADPROV.hasInferenceMeta, CLASS_STEP))
            if not reviewed:
                continue
            decision = UC03[f"a/{name}-review/{row['layout_key']}"]
            value = row[f"reviewed_{field}"]
            add_type_assertion(graph, decision, entity, classes, value)
            graph.add((CLASS_REVIEWER, RDF.type, ADPROV.Person))
            graph.add((decision, ADPROV.hasAcceptance, ADPROV.Accepted))
            graph.add((decision, ADPROV.acceptedBy, CLASS_REVIEWER))
            graph.add((decision, ADPROV.acceptedAt, Literal(row["reviewed_at"], datatype=XSD.dateTime)))
            graph.add((decision, ADPROV.supersedes, initial))
            if value:
                graph.add((entity, RDF.type, classes[value]))
            if field == "content_type" and row["note"]:
                graph.add((decision, RDFS.comment, Literal(f"Reviewer's note: {row['note']}")))


def add_type_assertion(graph: Graph, assertion: URIRef, entity: URIRef, classes: Namespace, value: str) -> None:
    """Without a class that fits, the assertion has an outcome instead of a value."""
    graph.add((assertion, RDF.type, ADPROV.Assertion))
    graph.add((assertion, ADPROV.assertedAbout, entity))
    graph.add((assertion, ADPROV.hasAssertionKind, ADPROV.DetectedType))
    if value:
        graph.add((assertion, ADPROV.hasValueEntity, classes[value]))
    else:
        graph.add((assertion, ADPROV.hasOutcome, ADPROV.Inconclusive))


def main() -> None:
    with MAPPING.open(encoding="utf-8", newline="") as stream:
        rows = [row for row in csv.DictReader(stream) if row["kind"] == "sheet"]
    with SCALE_REVIEW.open(encoding="utf-8", newline="") as stream:
        scales = list(csv.DictReader(stream))
    with CLASS_REVIEW.open(encoding="utf-8", newline="") as stream:
        classes = list(csv.DictReader(stream))
    for name in sorted({row["set"] for row in rows}):
        sheets = {URIRef(r["uc01_iri"]): URIRef(r["uc03_iri"]) for r in rows if r["set"] == name}
        for state in ("before", "after"):
            file = Path("data") / name / f"{state}.promoted.ttl"
            uc03 = Graph().parse(ROOT / "UC-03" / file)
            join(Graph().parse(ROOT / "UC-01" / file), uc03, sheets)
            if state == "after":
                correct_scales(uc03, [row for row in scales if row["set"] == name])
            classify(uc03, [row for row in classes if row["set"] == name], reviewed=state == "after")
            # Without fixed prefixes rdflib numbers them in a varying order, and the files change on every run.
            for prefix, namespace in PREFIXES.items():
                uc03.bind(prefix, namespace)
            output = ROOT / "integrated" / file
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_bytes(uc03.serialize(format="turtle", encoding="utf-8"))
            print(f"{name}-{state}: {len(uc03)} triples", flush=True)


if __name__ == "__main__":
    main()
