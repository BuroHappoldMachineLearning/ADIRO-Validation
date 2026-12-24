# /// script
# requires-python = ">=3.11"
# dependencies = ["pyoxigraph==0.5.14"]
# ///
# pyright: strict
"""Report exact page overlap for one UC-01 RDF export without importing values."""

import csv
import re
import sys
from collections import Counter
from collections.abc import Iterator
from pathlib import Path
from typing import cast

from pyoxigraph import BlankNode, Literal, NamedNode, QuerySolutions, RdfFormat, Store

ROOT = Path(__file__).resolve().parents[1]
Key = tuple[str, int]
Term = BlankNode | Literal | NamedNode | None
PAGES = """
PREFIX m: <https://w3id.org/adiro/adiro_drawing_metadata#>
PREFIX p: <https://w3id.org/adiro/adiro_provenance#>
SELECT DISTINCT ?sheet ?page ?hash ?number WHERE {
  ?sheet a m:DrawingSheet .
  OPTIONAL {
    ?sheet m:isOnPage ?page .
    OPTIONAL { ?page p:belongsToFile/p:contentHash ?hash }
    OPTIONAL { ?page p:pageNumber ?number }
  }
}
"""


def page_keys(path: Path) -> set[Key]:
    store = Store()
    formats = {".nq": RdfFormat.N_QUADS, ".ttl": RdfFormat.TURTLE}
    if path.suffix not in formats:
        raise SystemExit("Use a single .nq or .ttl export.")
    store.load(path=path, format=formats[path.suffix])
    rows = store.query(PAGES, use_default_graph_as_union=True)
    if not isinstance(rows, QuerySolutions):
        raise RuntimeError("Expected a SELECT result.")
    keys: set[Key] = set()
    sheets: set[str] = set()
    for sheet, _, digest, number in cast(Iterator[tuple[Term, Term, Term, Term]], rows):
        if not (isinstance(sheet, NamedNode) and isinstance(digest, Literal)
                and isinstance(number, Literal) and re.fullmatch("[a-fA-F0-9]{64}", digest.value)
                and re.fullmatch("[1-9][0-9]*", number.value)):
            raise SystemExit(f"{path.name}: missing or invalid sheet IRI, PDF hash or page number.")
        key = (digest.value.lower(), int(number.value))
        if key in keys or sheet.value in sheets:
            raise SystemExit(f"{path.name}: ambiguous sheet assignment at {key}.")
        keys.add(key)
        sheets.add(sheet.value)
    if not keys:
        raise SystemExit(f"{path.name}: no drawing sheets found.")
    return keys


def compare(export: Path) -> int:
    incoming = page_keys(export)
    remaining = incoming.copy()
    with (ROOT / "sources/drawing-sets.csv").open(encoding="utf-8", newline="") as stream:
        catalogue = list(csv.DictReader(stream))
    print("set,matched,uc03_only,uc01_only")
    missing = 0
    for entry in catalogue:
        name, digest = entry["set"], entry["sha256"]
        expected = page_keys(ROOT / "UC-03/data" / name / "after.promoted.ttl")
        if {key[0] for key in expected} != {digest}:
            raise SystemExit(f"{name}: UC-03 file hash differs from the source catalogue.")
        actual = {key for key in remaining if key[0] == digest}
        print(f"{name},{len(expected & actual)},{len(expected - actual)},{len(actual - expected)}")
        remaining -= actual
        missing += len(expected ^ actual)
    for digest, count in sorted(Counter(key[0] for key in remaining).items()):
        print(f"unknown-{digest},0,0,{count}")
    return 1 if missing or remaining else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: uv run scripts/compare_pages.py EXPORT.nq")
    sys.exit(compare(Path(sys.argv[1])))
