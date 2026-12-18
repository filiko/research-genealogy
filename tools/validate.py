#!/usr/bin/env python3
"""Validate a research genealogy file.

Structural checks only: ids, kinds, edge endpoints, protocol references and
safety statements. It does not judge whether a project is benign - that
judgment belongs to the lab, and the format only asks them to say it.

Usage:
    python tools/validate.py examples/example-project.genealogy.json
    python tools/validate.py --json examples/example-project.genealogy.json

Exit codes: 0 = no errors (warnings allowed), 1 = errors found, 2 = bad usage.
Standard library only, Python 3.9+.
"""

import argparse
import json
import re
import sys

VERSION = "0.1"
NODE_KINDS = {"sop", "step", "analysis", "dataset", "question"}
EDGE_RELATIONS = {
    "uses",
    "produces",
    "derived_from",
    "tests",
    "depends_on",
    "documented_by",
}
ID_PATTERN = re.compile(r"^[a-z0-9][a-z0-9._-]*$")
NEEDS_PROTOCOL = {"dataset", "analysis"}
NEEDS_SAFETY = {"dataset", "analysis"}


class Report:
    def __init__(self):
        self.errors = []
        self.warnings = []

    def error(self, where, message):
        self.errors.append(f"{where}: {message}")

    def warn(self, where, message):
        self.warnings.append(f"{where}: {message}")


def validate(doc, report):
    if not isinstance(doc, dict):
        report.error("root", "top level must be a JSON object")
        return

    version = doc.get("genealogy_version")
    if version != VERSION:
        report.error("genealogy_version", f"expected '{VERSION}', found {version!r}")

    project = doc.get("project")
    if not isinstance(project, dict):
        report.error("project", "missing or not an object")
    else:
        for field in ("id", "title", "domain"):
            if not isinstance(project.get(field), str) or not project[field].strip():
                report.error("project", f"'{field}' is required and must be a non-empty string")
        if isinstance(project.get("id"), str) and not ID_PATTERN.match(project["id"]):
            report.error("project.id", f"'{project['id']}' is not a valid id (lowercase, digits, dot, dash, underscore)")

    nodes = doc.get("nodes")
    if not isinstance(nodes, list) or not nodes:
        report.error("nodes", "must be a non-empty array")
        nodes = []
    edges = doc.get("edges")
    if not isinstance(edges, list):
        report.error("edges", "must be an array")
        edges = []

    ids = {}
    for index, node in enumerate(nodes):
        where = f"nodes[{index}]"
        if not isinstance(node, dict):
            report.error(where, "must be an object")
            continue
        node_id = node.get("id")
        if not isinstance(node_id, str) or not node_id:
            report.error(where, "'id' is required")
            continue
        if not ID_PATTERN.match(node_id):
            report.error(f"{where}.id", f"'{node_id}' is not a valid id (lowercase, digits, dot, dash, underscore)")
        if node_id in ids:
            report.error(f"{where}.id", f"duplicate id '{node_id}'")
            continue
        ids[node_id] = node

        kind = node.get("kind")
        if kind not in NODE_KINDS:
            report.error(f"{where}.kind", f"must be one of {sorted(NODE_KINDS)}, found {kind!r}")
        for field in ("title", "summary"):
            value = node.get(field)
            if not isinstance(value, str) or not value.strip():
                report.error(f"{where}.{field}", "required and must be a non-empty string")
        if node.get("redacted") is not None and not isinstance(node.get("redacted"), bool):
            report.error(f"{where}.redacted", "must be a boolean when present")

        provenance = node.get("provenance")
        if provenance is not None and not isinstance(provenance, dict):
            report.error(f"{where}.provenance", "must be an object when present")

        safety = node.get("safety")
        if safety is not None:
            if not isinstance(safety, dict):
                report.error(f"{where}.safety", "must be an object when present")
            else:
                if safety.get("classification") not in {"benign", "unclear", "harmful"}:
                    report.error(f"{where}.safety.classification", "must be 'benign', 'unclear' or 'harmful'")
                if not isinstance(safety.get("basis"), str) or not safety["basis"].strip():
                    report.error(f"{where}.safety.basis", "required: say why, in the lab's own terms")

        if kind in NEEDS_SAFETY and not safety:
            report.warn(f"{where}.safety", f"a '{kind}' node usually carries the lab's own safety statement")
        if node.get("redacted") and isinstance(node.get("summary"), str) and node["summary"].strip() == "":
            report.warn(f"{where}.summary", "redacted node should still say what kind of thing it was")

    for node_id, node in ids.items():
        protocol = (node.get("provenance") or {}).get("protocol")
        if node.get("kind") in NEEDS_PROTOCOL and not protocol:
            report.warn(f"nodes[{node_id}]", "a protocol reference is expected: which SOP or step this came from")
        elif protocol and protocol not in ids:
            report.error(f"nodes[{node_id}].provenance.protocol", f"references unknown node '{protocol}'")

    for index, edge in enumerate(edges):
        where = f"edges[{index}]"
        if not isinstance(edge, dict):
            report.error(where, "must be an object")
            continue
        source, target = edge.get("from"), edge.get("to")
        relation = edge.get("relation")
        if source not in ids:
            report.error(f"{where}.from", f"unknown node '{source}'")
        if target not in ids:
            report.error(f"{where}.to", f"unknown node '{target}'")
        if source and source == target:
            report.error(where, "a node cannot point at itself")
        if relation not in EDGE_RELATIONS:
            report.error(f"{where}.relation", f"must be one of {sorted(EDGE_RELATIONS)}, found {relation!r}")

    connected = set()
    for edge in edges:
        if isinstance(edge, dict):
            connected.add(edge.get("from"))
            connected.add(edge.get("to"))
    for node_id in ids:
        if node_id not in connected:
            report.warn(f"nodes[{node_id}]", "node is not connected to anything in the lineage")

    if not any(node.get("kind") == "sop" for node in ids.values()):
        report.warn("nodes", "no 'sop' node: a lineage with no protocol at its root")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Validate a research genealogy file.")
    parser.add_argument("path", help="path to a genealogy JSON file")
    parser.add_argument("--json", action="store_true", help="emit the report as JSON")
    args = parser.parse_args(argv)

    try:
        with open(args.path, "r", encoding="utf-8") as handle:
            doc = json.load(handle)
    except OSError as exc:
        print(f"cannot read {args.path}: {exc}", file=sys.stderr)
        return 2
    except json.JSONDecodeError as exc:
        print(f"{args.path} is not valid JSON: {exc}", file=sys.stderr)
        return 2

    report = Report()
    validate(doc, report)

    if args.json:
        print(json.dumps({"ok": not report.errors, "errors": report.errors, "warnings": report.warnings}, indent=2))
    else:
        for message in report.errors:
            print(f"ERROR  {message}")
        for message in report.warnings:
            print(f"WARN   {message}")
        if report.errors:
            print(f"\nFAIL  {len(report.errors)} error(s), {len(report.warnings)} warning(s)")
        elif report.warnings:
            print(f"\nPASS with {len(report.warnings)} warning(s)")
        else:
            print("\nPASS")

    return 1 if report.errors else 0


if __name__ == "__main__":
    sys.exit(main())
