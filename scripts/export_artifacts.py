from __future__ import annotations

import csv
from pathlib import Path

from pyshacl import validate
from rdflib import Graph

ROOT = Path(__file__).resolve().parent.parent
OUT_REPORT = ROOT / "tests" / "shacl-validation-report.ttl"
OUT_CSV = ROOT / "tests" / "cq1-cq8-results.csv"

DATA_FILES = [
    ROOT / "ontology" / "01-upper-bfo-iof-context.ttl",
    ROOT / "ontology" / "02-automotive-physical-ai-domain.ttl",
    ROOT / "ontology" / "03-agentic-llm-mcp-control.ttl",
    ROOT / "ontology" / "04-skos-multilingual-grounding.ttl",
    ROOT / "ontology" / "05-evolution-v1-to-v2-bridge.ttl",
    ROOT / "data" / "golden-closed-loop-abox.ttl",
]


def main() -> None:
    data = Graph()
    for path in DATA_FILES:
        data.parse(path, format="turtle")

    shacl = Graph()
    for path in sorted((ROOT / "shacl").glob("*.ttl")):
        shacl.parse(path, format="turtle")

    conforms, report_g, report_txt = validate(
        data,
        shacl_graph=shacl,
        inference="rdfs",
        advanced=True,
        inplace=True,
        abort_on_first=False,
        allow_infos=True,
        allow_warnings=True,
    )
    OUT_REPORT.write_text(report_g.serialize(format="turtle"), encoding="utf-8")
    if not conforms:
        print(report_txt)
        raise SystemExit(1)

    with OUT_CSV.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(["query", "row_index", "columns"])
        for qpath in sorted((ROOT / "sparql").glob("cq*.rq")):
            if "sparqlstar" in qpath.name:
                continue
            rows = list(data.query(qpath.read_text(encoding="utf-8")))
            for idx, row in enumerate(rows, start=1):
                joined = " | ".join("" if v is None else str(v) for v in row)
                writer.writerow([qpath.name, idx, joined])

    print(f"Wrote {OUT_REPORT.relative_to(ROOT)} and {OUT_CSV.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
