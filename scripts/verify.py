# /// script
# requires-python = ">=3.11"
# dependencies = ["rdflib==7.6.0"]
# ///
# pyright: strict
"""Compare the queries and SHACL reports of UC-01, UC-03 and the joined graphs with the reviewed snapshots."""

import csv
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, BadZipFile, ZipFile, ZipInfo

from rdflib.util import from_n3

ROOT = Path(__file__).resolve().parents[1]
CASE = ROOT / "UC-03"
EXPECTED = CASE / "expected-results"
UC01 = ROOT / "UC-01"
JOINED = ROOT / "integrated"
SHEET = re.compile(r"sha256:([0-9a-f]{64})/page/(\d+)/drawing(?:/|$)")
JOINED_IRI = re.compile(r"#(?:(?:layout|sheet)/([A-Z]+)/(\d+)(?:/|$)|project/([A-Z]+)$)")


def verify_files(folder: Path, manifest: Path) -> None:
    for line in manifest.read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        if hashlib.sha256((folder / name).read_bytes()).hexdigest() != digest:
            raise SystemExit(f"Checksum mismatch: {folder / name}")


def verify_queries(jena: Path, adiro: Path, case: Path = CASE) -> dict[str, bytes]:
    manifest = case / "expected-results" / "queries.csv"
    with manifest.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    snapshots = {
        f"{file.parent.name}-{file.name.split('.')[0]}"
        for file in (case / "data").glob("*/*.promoted.ttl")
    }
    queries = {file.stem for file in (case / "queries").glob("*.rq")}
    expected = {(snapshot, query) for snapshot in snapshots for query in queries}
    listed = {(r["snapshot"], r["query"]) for r in rows}
    if not rows or len(rows) != len(listed) or listed != expected:
        raise SystemExit("The snapshots or queries differ from the result manifest.")
    _ = subprocess.run(
        ["java", "-Xmx1800m", "-cp", str(jena / "lib" / "*"),
         ROOT / "scripts/Check.java", case, adiro / "src"],
        check=True,
    )
    files = {manifest.relative_to(ROOT).as_posix(): manifest.read_bytes()}
    for row in rows:
        output = case / "results" / row["snapshot"] / (row["query"] + ".tsv")
        header, *body = output.read_bytes().splitlines()
        normalized = b"\n".join([header, *sorted(body)]) + b"\n"
        if len(body) != int(row["rows"]) or hashlib.sha256(normalized).hexdigest() != row["sha256"]:
            raise SystemExit(f"Query result mismatch: {output}")
        files[output.relative_to(ROOT).as_posix()] = normalized
    print(f"{case.name}: matched {len(rows)} query results.", flush=True)
    return files


def verify_shapes(adiro: Path, case: Path = CASE) -> None:
    with (case / "expected-results" / "warnings.csv").open(encoding="utf-8", newline="") as stream:
        warnings = list(csv.DictReader(stream))
    for file in sorted((case / "data").glob("*/*.promoted.ttl")):
        dataset, state = file.parent.name, file.name.split(".")[0]
        report = case / "results" / f"{dataset}-{state}" / "shacl.txt"
        expected = [
            f"[Warning] {r['sheet']}: {r['warning']}" for r in warnings
            if r["set"] == dataset and r["state"] == state
        ]
        with report.open("w", encoding="utf-8") as stream:
            check = subprocess.run(
                [sys.executable, adiro / "scripts/validate_data.py", "--engine", "jena", file],
                stdout=stream,
                env={**os.environ, "PYTHONIOENCODING": "utf-8"},
            )
        lines = report.read_text(encoding="utf-8").splitlines()
        if check.returncode or not lines or sorted(lines[:-1]) != sorted(expected):
            raise SystemExit(f"SHACL check failed or warnings changed: {report}")
        print(f"{case.name} {dataset}-{state}: {lines[-1]}", flush=True)


def in_scope(spec: str, page: int) -> bool:
    for part in spec.split(","):
        first, _, last = part.partition("-")
        if int(first) <= page <= int(last or first):
            return True
    return False


def plain(text: str) -> str:
    """The text without differences of case, spacing or dash, which the titles read from a drawing can have."""
    return re.sub(r"\s*-\s*", "-", re.sub(r"\s+", " ", text.replace("\u2013", "-"))).strip().casefold()


def verify_uc01_answers() -> None:
    """Match the answers of each planned CQ with the expected answers, and compare the counts with the recorded baseline.

    A CQ with a page variable answers with sheets, which are matched on the pages in scope. One without (a count, or the
    details of a file) is matched on whole rows, over every page of the file. A repeated answer counts each time. Columns the plan lists under
    ignore_case_spacing_dashes are compared as plain text."""
    plan = json.loads((UC01 / "plan.json").read_text(encoding="utf-8"))
    sets = {entry["content_hash"]: entry for entry in plan["sets"]}
    with (UC01 / "expected-results" / "cq-comparison.csv").open(encoding="utf-8", newline="") as stream:
        baseline = {(row["state"], row["query"]): row for row in csv.DictReader(stream)}
    checked: set[tuple[str, str]] = set()
    for cq in plan["cqs"]:
        query = Path(cq["query"]).stem
        compare: list[str] = cq["compare"]
        loose: list[str] = cq.get("ignore_case_spacing_dashes", [])

        def values(row: dict[str, str], columns: list[str] = compare, loose: list[str] = loose) -> list[str]:
            return [plain(row[c]) if c in loose else row[c] for c in columns]

        for state_name, expected_file in cq["expected"].items():
            state = state_name.removesuffix("-review")
            with (UC01 / expected_file).open(encoding="utf-8", newline="") as stream:
                expected: Counter[tuple[str | int, ...]] = Counter(
                    (r["set"], *([int(r["page"])] if cq["page_variable"] else []), *values(r))
                    for r in csv.DictReader(stream)
                )
            answers: Counter[tuple[str | int, ...]] = Counter()
            out_of_scope: set[tuple[str, int]] = set()
            for entry in plan["sets"]:
                path = UC01 / "results" / f"{entry['name']}-{state}" / (query + ".tsv")
                header, *body = path.read_text(encoding="utf-8").splitlines()
                columns = [name.removeprefix("?") for name in header.split("\t")]
                for line in body:
                    row = dict(zip(columns, (str(from_n3(t)) if t else "" for t in line.split("\t"))))
                    if not cq["page_variable"]:
                        answers[(entry["name"], *values(row))] += 1
                        continue
                    match = SHEET.search(row[cq["page_variable"]])
                    if not match or match.group(1) not in sets:
                        raise SystemExit(f"Answer outside the plan's sets: {row}")
                    drawing_set, page = sets[match.group(1)], int(match.group(2))
                    if in_scope(drawing_set["pages_in_scope"], page):
                        answers[(drawing_set["name"], page, *values(row))] += 1
                    else:
                        out_of_scope.add((drawing_set["name"], page))
            counts = {"matched": (answers & expected).total(), "missing": (expected - answers).total(),
                      "unexpected": (answers - expected).total(), "out_of_scope": len(out_of_scope)}
            recorded = baseline.get((state, query))
            if recorded is None or any(int(recorded[key]) != value for key, value in counts.items()):
                raise SystemExit(f"UC-01 {query} {state} differs from the baseline: {counts}")
            checked.add((state, query))
            print(f"UC-01 {query} {state}: {counts}", flush=True)
    if checked != set(baseline):
        raise SystemExit("The UC-01 baseline lists a CQ or state the plan does not.")
    if {query for _, query in checked} != {file.stem for file in (UC01 / "queries").glob("*.rq")}:
        raise SystemExit("A UC-01 query is not in the plan.")


def verify_joined_answers() -> None:
    """Match the after-review answers on the pages in scope with the expected answers, as whole rows.

    An answer about a project has no page, so its page is empty and it is always compared."""
    plan = json.loads((UC01 / "plan.json").read_text(encoding="utf-8"))
    scope = {entry["name"]: entry["pages_in_scope"] for entry in plan["sets"]}
    for query in sorted((JOINED / "queries").glob("*.rq")):
        with (JOINED / "expected-results" / f"{query.stem}.csv").open(encoding="utf-8", newline="") as stream:
            fields, *reference = csv.reader(stream)
        answers: list[list[str]] = []
        for name, pages in scope.items():
            path = JOINED / "results" / f"{name}-after" / f"{query.stem}.tsv"
            header, *body = path.read_text(encoding="utf-8").splitlines()
            if ["set", "page", *(column.removeprefix("?") for column in header.split("\t"))] != fields:
                raise SystemExit(f"Columns differ from the expected answers: {query.stem}.")
            for line in body:
                terms = [str(from_n3(term)) if term else "" for term in line.split("\t")]
                match = JOINED_IRI.search(terms[0])
                if not match or name not in (match.group(1), match.group(3)):
                    raise SystemExit(f"Answer without a layout, sheet or project of {name}: {line}")
                if match.group(3):
                    answers.append([name, "", *terms])
                    continue
                page = int(match.group(2)) + 1  # The identifier counts pages from zero.
                if in_scope(pages, page):
                    answers.append([name, str(page), *terms])
        if sorted(answers) != sorted(reference):
            raise SystemExit(f"Joined answers differ from the expected answers: {query.stem}.")
        print(f"integrated {query.stem} after: matched {len(answers)} answers.", flush=True)


def verify_summaries() -> None:
    """Compare the public CSVs against the generated terms, including repeated answers."""
    with (EXPECTED / "counts.csv").open(encoding="utf-8", newline="") as stream:
        counts = list(csv.DictReader(stream))
    with (EXPECTED / "warnings.csv").open(encoding="utf-8", newline="") as stream:
        warnings = list(csv.DictReader(stream))
    sets = sorted(f.parent.name for f in (CASE / "data").glob("*/after.promoted.ttl"))
    skipped = {"1.3", "1.4", "I1", "I2"}
    questions = {f.stem for f in (CASE / "queries").glob("*.rq")} | skipped | {"7.4"}
    if sorted(row["query"] for row in counts) != sorted(questions):
        raise SystemExit("Missing, unexpected or duplicate row in counts.csv.")
    for row in counts:
        query = row["query"]
        if query in skipped:
            if any(value != "skipped" for key, value in row.items() if key != "query"):
                raise SystemExit(f"Expected skipped status for {query}.")
            continue
        columns: list[str] = []
        answers: list[list[str]] = []
        for state in ("before", "after"):
            total = 0
            for dataset in sets:
                if query == "7.4":
                    size = sum(1 for r in warnings if r["state"] == state and r["set"] == dataset
                               and "same layout number" in r["warning"])
                else:
                    path = CASE / "results" / f"{dataset}-{state}" / (query + ".tsv")
                    header, *body = path.read_text(encoding="utf-8").splitlines()
                    size = len(body)
                    if query in {"listing-1", "listing-2"}:
                        columns = ["state", "set", *header.split("\t")]
                        for line in body:
                            terms = [str(from_n3(term)) if term else "" for term in line.split("\t")]
                            answers.append([state, dataset, *terms])
                if state == "after" and size != int(row["after_" + dataset]):
                    raise SystemExit(f"Unexpected count for {dataset} {query}.")
                total += size
            if total != int(row[state]):
                raise SystemExit(f"Unexpected total for {state} {query}.")
        if query in {"listing-1", "listing-2"}:
            with (EXPECTED / (query + ".csv")).open(encoding="utf-8", newline="") as stream:
                fields, *reference = csv.reader(stream)
            if fields != columns or sorted(reference) != sorted(answers):
                raise SystemExit(f"Worked example differs from the query results: {query}.")
    print("Matched the count table and both worked examples.", flush=True)


def archive_matches(archive: Path, checksum: Path, files: dict[str, bytes]) -> bool:
    """Compare the archived files, not the ZIP bytes, because compression can differ between platforms."""
    if not archive.is_file() or not checksum.is_file():
        return False
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    if checksum.read_bytes() != f"{digest}  {archive.name}\n".encode("ascii"):
        return False
    try:
        with ZipFile(archive) as current:
            return current.namelist() == sorted(files) and all(
                current.read(name) == data for name, data in files.items())
    except BadZipFile:
        return False


def write_archive(folder: Path, files: dict[str, bytes]) -> None:
    """Publish the verified bytes only after all query, summary and SHACL checks pass."""
    folder.mkdir(exist_ok=True)
    archive = folder / "sparql-results.zip"
    checksum = folder / "SHA256SUMS"
    if archive_matches(archive, checksum, files):
        print(f"Unchanged: {archive.name}", flush=True)
        return
    with TemporaryDirectory(dir=folder) as temp:
        staged = Path(temp) / archive.name
        with ZipFile(staged, "w") as output:
            for name, data in sorted(files.items()):
                # ZipInfo defaults to 1980-01-01. Keep metadata independent of host and file times.
                entry = ZipInfo(name)
                entry.create_system = 3
                entry.external_attr = 0o100644 << 16
                output.writestr(entry, data, compress_type=ZIP_DEFLATED, compresslevel=9)

        digest = hashlib.sha256(staged.read_bytes()).hexdigest()
        sidecar = Path(temp) / checksum.name
        sidecar.write_bytes(f"{digest}  {archive.name}\n".encode("ascii"))

        # Stage both files on the destination filesystem. Restore the old ZIP on a failed second rename.
        backup = Path(temp) / "previous.zip"
        if archive.exists():
            shutil.copyfile(archive, backup)
        staged.replace(archive)
        try:
            sidecar.replace(checksum)
        except OSError:
            if backup.exists():
                backup.replace(archive)
            else:
                archive.unlink()
            raise
    print(f"Updated: {archive.name} ({len(files)} files)", flush=True)


def main() -> None:
    if not os.getenv("ADIRO_HOME") or not os.getenv("JENA_HOME"):
        raise SystemExit("Set ADIRO_HOME and JENA_HOME as shown in docs/reproduction.md.")
    adiro = Path(os.environ["ADIRO_HOME"]).resolve()
    jena = Path(os.environ["JENA_HOME"]).resolve()
    if not (jena / "lib/jena-core-5.6.0.jar").is_file():
        raise SystemExit("JENA_HOME must point to Apache Jena 5.6.0.")
    verify_files(ROOT, ROOT / "SHA256SUMS")
    verify_files(adiro, ROOT / "scripts/ADIRO.sha256")
    files = verify_queries(jena, adiro)
    verify_shapes(adiro)
    verify_summaries()
    files |= verify_queries(jena, adiro, UC01)
    verify_shapes(adiro, UC01)
    verify_uc01_answers()
    files |= verify_queries(jena, adiro, JOINED)
    verify_shapes(adiro, JOINED)
    verify_joined_answers()
    write_archive(ROOT / "results", files)
    print("Verification of UC-01, UC-03 and the joined graphs passed.")


if __name__ == "__main__":
    main()
