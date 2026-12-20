from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
from pathlib import Path
from typing import Any

from rdflib import Graph, Literal, Namespace, RDF, URIRef

ROOT = Path(__file__).resolve().parent.parent
CTX = Namespace("http://neurozeljko.org/ontologies/automotive-ai/upper-bfo-iof-context#")
AUTO = Namespace("http://neurozeljko.org/ontologies/automotive-ai/automotive-physical-ai-domain#")
AGT = Namespace("http://neurozeljko.org/ontologies/automotive-ai/agentic-llm-mcp-control#")
SKG = Namespace("http://neurozeljko.org/ontologies/automotive-ai/skos-multilingual-grounding#")
EVO = Namespace("http://neurozeljko.org/ontologies/automotive-ai/evolution-v1-to-v2-bridge#")
DATA = Namespace("http://neurozeljko.org/ontologies/automotive-ai/data#")
ODRL = Namespace("http://www.w3.org/ns/odrl/2/")
PROV = Namespace("http://www.w3.org/ns/prov#")

DEFAULT_MODULES = [
    ROOT / "ontology" / "01-upper-bfo-iof-context.ttl",
    ROOT / "ontology" / "02-automotive-physical-ai-domain.ttl",
    ROOT / "ontology" / "03-agentic-llm-mcp-control.ttl",
    ROOT / "ontology" / "04-skos-multilingual-grounding.ttl",
    ROOT / "ontology" / "05-evolution-v1-to-v2-bridge.ttl",
    ROOT / "data" / "golden-closed-loop-abox.ttl",
]

CLASSIFICATION_RANKS: dict[URIRef, int] = {
    AGT.Public: 0,
    AGT.OEM_Internal: 1,
    AGT.CatenaX_BPN_Restricted: 2,
    AGT.Tier3_TradeSecret: 3,
    AGT.ExportControlled: 4,
}

TAINTED_CLASSES: set[URIRef] = {
    AGT.Tier3_TradeSecret,
    AGT.ExportControlled,
}

JSONLD_CONTEXT: dict[str, str] = {
    "ctx": str(CTX),
    "auto": str(AUTO),
    "agt": str(AGT),
    "skg": str(SKG),
    "evo": str(EVO),
    "data": str(DATA),
    "odrl": str(ODRL),
    "prov": str(PROV),
}


def load_graph(files: list[Path] | None = None) -> Graph:
    graph = Graph()
    for path in files or DEFAULT_MODULES:
        graph.parse(path, format="turtle")
    return graph


def _serialize_term(term: Any) -> dict[str, Any]:
    if isinstance(term, URIRef):
        return {"@id": str(term)}
    if isinstance(term, Literal):
        entry: dict[str, Any] = {"@value": str(term)}
        if term.language:
            entry["@language"] = term.language
        elif term.datatype:
            entry["@type"] = str(term.datatype)
        return entry
    return {"@id": str(term)}


def _node_to_jsonld(graph: Graph, subject: URIRef) -> dict[str, Any]:
    props: dict[str, list[dict[str, Any]]] = {}
    for pred, obj in graph.predicate_objects(subject):
        key = "@type" if pred == RDF.type else str(pred)
        props.setdefault(key, []).append(_serialize_term(obj))

    node: dict[str, Any] = {"@id": str(subject)}
    for key in sorted(props):
        values = sorted(props[key], key=lambda item: json.dumps(item, sort_keys=True))
        if key == "@type":
            node[key] = [v["@id"] for v in values]
        else:
            node[key] = values[0] if len(values) == 1 else values
    return node


def _transitive_taint_sources(graph: Graph, entity: URIRef) -> list[URIRef]:
    visited: set[URIRef] = set()
    stack: list[URIRef] = list(graph.objects(entity, PROV.wasDerivedFrom))
    stack.extend(graph.objects(entity, AGT.derivedFromTaintedSource))
    tainted: set[URIRef] = set()

    while stack:
        current = stack.pop()
        if not isinstance(current, URIRef) or current in visited:
            continue
        visited.add(current)
        cls = graph.value(current, AGT.baseClassification)
        if cls in TAINTED_CLASSES:
            tainted.add(current)
        for nxt in graph.objects(current, PROV.wasDerivedFrom):
            if isinstance(nxt, URIRef) and nxt not in visited:
                stack.append(nxt)
    return sorted(tainted, key=str)


def _effective_rank(graph: Graph, entity: URIRef) -> int:
    rank = 0
    direct = graph.value(entity, AGT.baseClassification)
    if direct in CLASSIFICATION_RANKS:
        rank = max(rank, CLASSIFICATION_RANKS[direct])
    for src in _transitive_taint_sources(graph, entity):
        src_cls = graph.value(src, AGT.baseClassification)
        if src_cls in CLASSIFICATION_RANKS:
            rank = max(rank, CLASSIFICATION_RANKS[src_cls])
    return rank


def _is_prohibited(
    graph: Graph,
    policy: URIRef,
    agent: URIRef,
    roles: set[URIRef],
    entity: URIRef,
) -> bool:
    for prohib in graph.objects(policy, ODRL.prohibition):
        if (prohib, ODRL.target, entity) not in graph:
            continue
        assignees = set(graph.objects(prohib, ODRL.assignee))
        prohib_roles = set(graph.objects(prohib, AGT.appliesToAgentRole))
        if agent in assignees or bool(roles & prohib_roles):
            return True
    return False


def _bpn_denied(
    graph: Graph,
    policy: URIRef,
    agent: URIRef,
    roles: set[URIRef],
    entity: URIRef,
    bpn_code: str | None,
) -> bool:
    if bpn_code is None:
        return False
    matched_permission = False
    for perm in graph.objects(policy, ODRL.permission):
        if (perm, ODRL.target, entity) not in graph:
            continue
        assignees = set(graph.objects(perm, ODRL.assignee))
        perm_roles = set(graph.objects(perm, AGT.appliesToAgentRole))
        if not (agent in assignees or bool(roles & perm_roles)):
            continue
        patterns = [str(p) for p in graph.objects(perm, AGT.allowedBPNPattern)]
        if patterns:
            matched_permission = True
            if any(re.fullmatch(pat, bpn_code) for pat in patterns):
                return False
    return matched_permission


def _related_claims(graph: Graph, allowed_entities: set[URIRef], slice_uri: URIRef) -> list[URIRef]:
    situations: set[URIRef] = set()
    if (slice_uri, RDF.type, CTX.SemanticContextSituation) in graph:
        situations.add(slice_uri)
    for ent in allowed_entities:
        if (ent, RDF.type, AUTO.PhysicalAIIncidentSituation) in graph:
            situations.add(ent)
        for sit in graph.subjects(AUTO.involvesVehicle, ent):
            if isinstance(sit, URIRef):
                situations.add(sit)

    claims: set[URIRef] = set()
    for sit in situations:
        for claim in graph.subjects(AGT.aboutSituation, sit):
            if isinstance(claim, URIRef) and (claim, RDF.type, AGT.EpistemicClaim) in graph:
                claims.add(claim)
    return sorted(claims, key=str)


def compile_context(
    graph: Graph,
    agent: URIRef,
    slice_uri: URIRef,
    policy: URIRef,
    bpn_code: str | None = None,
) -> dict[str, Any]:
    if (policy, RDF.type, AGT.ContextWindowPolicy) not in graph:
        raise ValueError(f"Unknown ContextWindowPolicy: {policy}")

    roles = {r for r in graph.objects(agent, CTX.hasRole) if isinstance(r, URIRef)}
    role_ranks = [
        CLASSIFICATION_RANKS[cls]
        for role in roles
        for cls in graph.objects(role, AGT.maxClearedClassification)
        if cls in CLASSIFICATION_RANKS
    ]
    max_role_rank = max(role_ranks) if role_ranks else 0

    budget_lit = graph.value(slice_uri, AGT.maxTokenBudget)
    max_tokens = int(budget_lit) if budget_lit is not None else 8192

    slice_entities = sorted(
        {e for e in graph.objects(slice_uri, CTX.includesEntityInSlice) if isinstance(e, URIRef)},
        key=str,
    )

    allowed_entities: list[URIRef] = []
    redacted_entities: list[dict[str, Any]] = []

    for ent in slice_entities:
        reasons: list[str] = []
        if _is_prohibited(graph, policy, agent, roles, ent):
            reasons.append("odrl_prohibition")
        ent_rank = _effective_rank(graph, ent)
        if ent_rank > max_role_rank:
            reasons.append("clearance_exceeded")
        if _bpn_denied(graph, policy, agent, roles, ent, bpn_code):
            reasons.append("bpn_pattern_mismatch")

        if reasons:
            redacted_entities.append({"entity": str(ent), "reasons": reasons})
        else:
            allowed_entities.append(ent)

    graph_nodes = [_node_to_jsonld(graph, ent) for ent in allowed_entities]

    suppressed_claims: list[dict[str, Any]] = []
    for claim in _related_claims(graph, set(allowed_entities), slice_uri):
        status = graph.value(claim, AGT.hasArgumentationStatus)
        taints = _transitive_taint_sources(graph, claim)
        reasons = []
        if status in (AGT.Defeated, AGT.Contested, AGT.Undecided):
            reasons.append(f"argumentation_status:{str(status).split('#')[-1]}")
        if taints:
            reasons.append("tainted_source")

        if reasons:
            suppressed_claims.append(
                {
                    "claim": str(claim),
                    "reasons": reasons,
                    "tainted_sources": [str(t) for t in taints],
                }
            )
        else:
            graph_nodes.append(_node_to_jsonld(graph, claim))

    obligations = sorted(str(d) for d in graph.objects(policy, ODRL.obligation))

    canonical_body: dict[str, Any] = {
        "@context": JSONLD_CONTEXT,
        "@graph": sorted(graph_nodes, key=lambda n: n["@id"]),
    }
    canonical_bytes = json.dumps(
        canonical_body, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")
    digest = hashlib.sha256(canonical_bytes).hexdigest()
    estimated_tokens = max(1, math.ceil(len(canonical_bytes) / 4))

    return {
        **canonical_body,
        "audit": {
            "agent": str(agent),
            "slice": str(slice_uri),
            "policy": str(policy),
            "bpn": bpn_code,
            "context_hash": f"sha256:{digest}",
            "max_token_budget": max_tokens,
            "estimated_tokens": estimated_tokens,
            "within_budget": estimated_tokens <= max_tokens,
            "allowed_count": len(allowed_entities),
            "redacted_entities": redacted_entities,
            "suppressed_claims": suppressed_claims,
            "obligations": obligations,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Compile ODRL-filtered JSON-LD context slice.")
    parser.add_argument("--agent", default=str(DATA.Agent_Homologation))
    parser.add_argument("--slice", dest="slice_uri", default=str(DATA.Slice_Incident_01))
    parser.add_argument("--policy", default=str(DATA.Policy_CatenaX_ContextWindow_v1))
    parser.add_argument("--bpn", default="BPNL00000000OEM1")
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args()

    graph = load_graph()
    result = compile_context(
        graph=graph,
        agent=URIRef(args.agent),
        slice_uri=URIRef(args.slice_uri),
        policy=URIRef(args.policy),
        bpn_code=args.bpn,
    )
    rendered = json.dumps(result, indent=2, sort_keys=True, ensure_ascii=False)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
    else:
        print(rendered)

    if args.strict and not result["audit"]["within_budget"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
