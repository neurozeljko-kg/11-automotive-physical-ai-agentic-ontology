from __future__ import annotations

import re
import sqlite3
import sys
from pathlib import Path

import pytest
from pyshacl import validate
from rdflib import Graph, Literal, Namespace, OWL, RDF, RDFS, URIRef, XSD

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from mappings.seed_enterprise_db import seed_database  # noqa: E402
from src.context_compiler import compile_context  # noqa: E402

CTX = Namespace("http://neurozeljko.org/ontologies/automotive-ai/upper-bfo-iof-context#")
AUTO = Namespace("http://neurozeljko.org/ontologies/automotive-ai/automotive-physical-ai-domain#")
AGT = Namespace("http://neurozeljko.org/ontologies/automotive-ai/agentic-llm-mcp-control#")
SKG = Namespace("http://neurozeljko.org/ontologies/automotive-ai/skos-multilingual-grounding#")
EVO = Namespace("http://neurozeljko.org/ontologies/automotive-ai/evolution-v1-to-v2-bridge#")
DATA = Namespace("http://neurozeljko.org/ontologies/automotive-ai/data#")
SKOS = Namespace("http://www.w3.org/2004/02/skos/core#")
OC = Namespace("http://neurozeljko.org/ontologies/ontoclean#")

ONTOLOGY_FILES = sorted((ROOT / "ontology").glob("*.ttl"))
GOLDEN_ABOX = ROOT / "data" / "golden-closed-loop-abox.ttl"
RDF12_FILE = ROOT / "data" / "epistemic-evidence-rdf12.ttl"
SHACL_DIR = ROOT / "shacl"
SPARQL_DIR = ROOT / "sparql"


def _load_merged(include_abox: bool = True) -> Graph:
    g = Graph()
    for path in ONTOLOGY_FILES:
        g.parse(path, format="turtle")
    if include_abox:
        g.parse(GOLDEN_ABOX, format="turtle")
    return g


def _load_shacl(names: list[str] | None = None) -> Graph:
    s = Graph()
    paths = [SHACL_DIR / n for n in names] if names else sorted(SHACL_DIR.glob("*.ttl"))
    for path in paths:
        s.parse(path, format="turtle")
    return s


def _validate_graph(data_g: Graph, shape_names: list[str] | None = None, advanced: bool = False):
    return validate(
        data_g,
        shacl_graph=_load_shacl(shape_names),
        inference="rdfs",
        advanced=advanced,
        inplace=advanced,
        abort_on_first=False,
        allow_infos=True,
        allow_warnings=True,
    )


def test_ontology_modules_and_abox_load():
    assert len(ONTOLOGY_FILES) == 5
    g = _load_merged(include_abox=True)
    assert len(g) >= 2300
    assert (AUTO.ASIL_D, RDF.type, AUTO.ASILLevel) in g
    assert (AUTO.UNR156_RXSWIN_UpdateBlock, RDF.type, AUTO.ComplianceGateDecision) in g
    assert (EVO.Rule_Split_SafetyLevel_v1_to_v2, EVO.replacedByIRI, AUTO.ASIL_D) in g
    assert (EVO.Rule_Rename_OTA_Block_v1_to_v2, EVO.deprecatedSourceIRI, AUTO.BlockOTA_ReHomologationRequired) in g


def test_full_shacl_and_af_inference_conforms():
    g = _load_merged(include_abox=True)
    conforms, _, report_txt = _validate_graph(g, advanced=True)
    assert conforms, report_txt
    assert "Severity: sh:Violation" not in report_txt
    # SHACL-AF materialized inferences
    assert (DATA.Inverter_VIN002, AUTO.affectedByBatch, DATA.Batch_T3_SiC_2026Q4) in g
    assert (DATA.Inverter_VIN002, AUTO.exposedToDefect, DATA.Defect_SiC_ThermalCrack) in g
    assert (DATA.Inverter_VIN002, AUTO.exposedToCVE, DATA.CVE_2026_48102) in g
    assert (DATA.VIN_002, RDF.type, AUTO.RecallCandidateVehicle) in g
    assert (DATA.Claim_T3_BatterySelfDecl, AGT.hasEffectiveTaintFrom, AGT.Tier3_TradeSecret) in g


def test_negative_mcp_autonomous_allow_side_effect():
    g = _load_merged()
    g.set((DATA.Invoc_02_Quarantine_Quorum, AGT.hasGovernanceDecision, AGT.Autonomous_Allow))
    conforms, _, report = _validate_graph(g, ["01-agent-mcp-action-guardrails.ttl"])
    assert not conforms
    assert "Autonomous_Allow cannot authorize a side-effecting tool" in report


def test_negative_mcp_quorum_shortfall():
    g = _load_merged()
    g.remove((DATA.Invoc_02_Quarantine_Quorum, AGT.approvedByAgent, DATA.Agent_Homologation))
    conforms, _, report = _validate_graph(g, ["01-agent-mcp-action-guardrails.ttl"])
    assert not conforms
    assert "DualAgent_Consensus" in report


def test_negative_mcp_critical_tool_missing_hitl():
    g = _load_merged()
    g.set((DATA.Tool_PushOTA, AGT.requiresHumanSignOff, Literal(False)))
    conforms, _, report = _validate_graph(g, ["01-agent-mcp-action-guardrails.ttl"])
    assert not conforms
    assert "human sign-off" in report


def test_negative_disallowed_a2a_handoff():
    g = _load_merged()
    bad = DATA.Handoff_Invalid_Test
    g.add((bad, RDF.type, AGT.A2AHandoffEvent))
    g.add((bad, AGT.handoffFromAgent, DATA.Agent_FactoryExec))
    g.add((bad, AGT.handoffToAgent, DATA.Agent_FleetVLA))
    g.add((bad, AGT.transfersContextSlice, DATA.Slice_Incident_01))
    g.add((bad, AGT.usesHandoffProtocol, DATA.Protocol_A2A_mTLS_v1))
    conforms, _, report = _validate_graph(g, ["01-agent-mcp-action-guardrails.ttl"])
    assert not conforms
    assert "Disallowed A2A handoff" in report


def test_negative_low_trust_claim_warranted():
    g = _load_merged()
    g.set((DATA.Claim_VLA_RoadClear, AGT.hasArgumentationStatus, AGT.Warranted))
    conforms, _, report = _validate_graph(g, ["02-physical-ai-sotif-openodd.ttl"])
    assert not conforms
    assert "Low-trust epistemic tier" in report


def test_negative_tainted_claim_warranted():
    g = _load_merged()
    g.set((DATA.Claim_T3_BatterySelfDecl, AGT.hasArgumentationStatus, AGT.Warranted))
    conforms, _, report = _validate_graph(g, ["02-physical-ai-sotif-openodd.ttl"])
    assert not conforms
    assert "tainted source" in report


def test_negative_qudt_unit_mismatch():
    g = _load_merged()
    g.set((DATA.QV_PeakTemp_Incident01, AUTO.hasUnit, AUTO.KG_CO2E_PER_KWH))
    conforms, _, report = _validate_graph(g, ["02-physical-ai-sotif-openodd.ttl"])
    assert not conforms
    assert "Incompatible QUDT unit" in report


def test_negative_inverted_valid_time():
    g = _load_merged()
    g.set((DATA.VT_Incident_01, CTX.validTo, Literal("2026-12-18T06:40:00Z", datatype=XSD.dateTime)))
    conforms, _, report = _validate_graph(g, ["02-physical-ai-sotif-openodd.ttl"])
    assert not conforms
    assert "precedes validFrom" in report


def test_negative_battery_passport_allow_without_evidence():
    g = _load_merged()
    g.remove((DATA.BatteryPassport_VIN001, AUTO.supportedByEvidence, DATA.Evidence_CSMS_Audit_01))
    conforms, _, report = _validate_graph(g, ["03-battery-passport-unr156-gates.ttl"])
    assert not conforms
    assert "without verification evidence" in report


def test_negative_ota_type_approval_and_cve_allow():
    g = _load_merged()
    g.set((DATA.OTA_Inverter_Hotfix_01, AUTO.hasComplianceDecision, AUTO.AllowRelease))
    conforms, _, report = _validate_graph(g, ["03-battery-passport-unr156-gates.ttl"])
    assert not conforms
    assert "type-approval-changing OTA" in report
    assert "CVSS >= 7.0" in report


def test_negative_odrl_prompt_leakage():
    g = _load_merged()
    ev = DATA.PromptCompile_Leaked
    g.add((ev, RDF.type, AGT.PromptCompilationEvent))
    g.add((ev, AGT.compiledForAgent, DATA.Agent_Homologation))
    g.add((ev, AGT.compiledContextSlice, DATA.Slice_BatteryAudit_LeakCheck))
    g.add((ev, AGT.enforcesPolicy, DATA.Policy_CatenaX_ContextWindow_v1))
    g.add((ev, AGT.contextWindowCleared, Literal(True)))
    conforms, _, report = _validate_graph(g, ["04-odrl22-context-sovereignty.ttl"])
    assert not conforms
    assert "ODRL prohibition violation" in report
    assert "Classification breach" in report


def test_negative_skos_missing_language_tag():
    g = _load_merged(include_abox=False)
    c = SKG.Concept_IncompleteLang_Test
    g.add((c, RDF.type, SKOS.Concept))
    g.add((c, SKOS.inScheme, SKG.AutoPhysicalAIScheme))
    g.add((c, SKOS.prefLabel, Literal("Test Concept", lang="en")))
    conforms, _, report = _validate_graph(g, ["skos-and-evolution-shapes.ttl"])
    assert not conforms
    assert "Missing required skos:prefLabel" in report


def test_negative_skos_s14_duplicate_preflabel():
    g = _load_merged(include_abox=False)
    g.add((SKG.Concept_BatteryPassport, SKOS.prefLabel, Literal("Battery Pass Duplicate", lang="en")))
    conforms, _, report = _validate_graph(g, ["skos-and-evolution-shapes.ttl"])
    assert not conforms
    assert "SKOS S14" in report


def test_negative_skos_s27_hierarchy_related_conflict():
    g = _load_merged(include_abox=False)
    g.add((SKG.Concept_SafetyAndCompliance, SKOS.related, SKG.Concept_ASIL_D))
    conforms, _, report = _validate_graph(g, ["skos-and-evolution-shapes.ttl"])
    assert not conforms
    assert "SKOS S27" in report


def test_negative_evolution_breaking_flag_mismatch():
    g = _load_merged(include_abox=False)
    g.set((EVO.DepNotice_LegacyOTABlock_v1, EVO.isBreakingChange, Literal(True)))
    conforms, _, report = _validate_graph(g, ["skos-and-evolution-shapes.ttl"])
    assert not conforms
    assert "isBreakingChange disagrees" in report


def test_competency_questions_cq1_to_cq8():
    g = _load_merged(include_abox=True)

    def run(filename: str):
        return list(g.query((SPARQL_DIR / filename).read_text(encoding="utf-8")))

    cq1 = run("cq1-closed-loop-blast-radius-eur.rq")
    assert len(cq1) == 2
    assert {str(r[6]) for r in cq1} == {"WBA11EV2026000001", "WBA11EV2026000002"}

    cq2 = run("cq2-rdf12-epistemic-conflict-audit.rq")
    assert len(cq2) == 2

    cq3 = run("cq3-odrl22-context-window-filter.rq")
    decisions = {(str(r[0]), str(r[2]), str(r[4])) for r in cq3}
    assert (str(DATA.Slice_BatteryAudit_LeakCheck), str(DATA.SM_CellChemistry_Secret), "REDACT") in decisions
    assert (str(DATA.Slice_Incident_01), str(DATA.SM_PCF_Shared), "ALLOW") in decisions

    cq4 = run("cq4-multiagent-a2a-mcp-routing.rq")
    assert len(cq4) == 4
    assert {str(r[8]) for r in cq4} == {
        str(AGT.Autonomous_Allow),
        str(AGT.DualAgent_Consensus),
        str(AGT.Escalate_HITL),
        str(AGT.Hard_Block),
    }

    cq5 = run("cq5-eu-battery-passport-2027-gate.rq")
    assert len(cq5) == 3

    cq6 = run("cq6-unr156-ota-bitemporal-bom.rq")
    assert len(cq6) == 4

    cq7 = run("cq7-multilingual-skos-grounding.rq")
    assert len(cq7) == 6

    cq8 = run("cq8-ontoclean-evolution-governance.rq")
    assert len(cq8) == 3
    assert all(str(r[3]) == "OK" for r in cq8)


def test_cq8_detects_ontoclean_anti_rigid_superclass():
    g = _load_merged(include_abox=False)
    g.add((DATA.TestRigidSub, RDF.type, OWL.Class))
    g.add((DATA.TestAntiRigidSup, RDF.type, OWL.Class))
    g.add((DATA.TestRigidSub, RDFS.subClassOf, DATA.TestAntiRigidSup))
    g.add((DATA.TestRigidSub, OC.rigidity, Literal("+R")))
    g.add((DATA.TestAntiRigidSup, OC.rigidity, Literal("~R")))
    rows = list(g.query((SPARQL_DIR / "cq8-ontoclean-evolution-governance.rq").read_text(encoding="utf-8")))
    assert any(str(r[0]) == "ONTOCLEAN_ANTI_RIGID_PARENT" and str(r[3]) == "VIOLATION" for r in rows)


def test_context_compiler_redacts_secret_and_hashes_deterministically():
    g = _load_merged(include_abox=True)
    out1 = compile_context(
        g,
        agent=DATA.Agent_Homologation,
        slice_uri=DATA.Slice_BatteryAudit_LeakCheck,
        policy=DATA.Policy_CatenaX_ContextWindow_v1,
        bpn_code="BPNL00000000OEM1",
    )
    out2 = compile_context(
        g,
        agent=DATA.Agent_Homologation,
        slice_uri=DATA.Slice_BatteryAudit_LeakCheck,
        policy=DATA.Policy_CatenaX_ContextWindow_v1,
        bpn_code="BPNL00000000OEM1",
    )
    assert out1["audit"]["context_hash"] == out2["audit"]["context_hash"]
    assert re.fullmatch(r"sha256:[a-f0-9]{64}", out1["audit"]["context_hash"])
    node_ids = {n["@id"] for n in out1["@graph"]}
    assert str(DATA.SM_CellChemistry_Secret) not in node_ids
    assert str(DATA.SM_BatteryPassport_Public) in node_ids
    assert any(r["entity"] == str(DATA.SM_CellChemistry_Secret) for r in out1["audit"]["redacted_entities"])

    incident_out = compile_context(
        g,
        agent=DATA.Agent_Homologation,
        slice_uri=DATA.Slice_Incident_01,
        policy=DATA.Policy_CatenaX_ContextWindow_v1,
        bpn_code="BPNL00000000OEM1",
    )
    suppressed = {c["claim"] for c in incident_out["audit"]["suppressed_claims"]}
    assert str(DATA.Claim_VLA_RoadClear) in suppressed
    assert str(DATA.Claim_T3_BatterySelfDecl) in suppressed

    blocked_bpn = compile_context(
        g,
        agent=DATA.Agent_Homologation,
        slice_uri=DATA.Slice_Incident_01,
        policy=DATA.Policy_CatenaX_ContextWindow_v1,
        bpn_code="BPNL99999999EXT9",
    )
    blocked_ids = {r["entity"] for r in blocked_bpn["audit"]["redacted_entities"]}
    assert str(DATA.SM_BatteryPassport_Public) in blocked_ids
    assert str(DATA.SM_PCF_Shared) in blocked_ids


def test_sqlite_seed_and_recursive_blast_radius(tmp_path: Path):
    db_path = tmp_path / "enterprise.db"
    seed_database(db_path, vin_count=520, seed=42)
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()

    assert cur.execute("SELECT COUNT(*) FROM vehicles").fetchone()[0] == 520
    assert cur.execute(
        "SELECT COUNT(*) FROM battery_passports WHERE compliance_decision = 'HoldHomologation'"
    ).fetchone()[0] == 26

    affected, recall_eur = cur.execute(
        """
        WITH RECURSIVE lineage(batch_code) AS (
            SELECT batch_code FROM defect_alerts WHERE alert_id = 'ALERT-SIC-2026-01'
            UNION ALL
            SELECT b.batch_code FROM vda4987_batches b
            JOIN lineage l ON b.upstream_batch_code = l.batch_code
        )
        SELECT COUNT(DISTINCT i.vin),
               COUNT(DISTINCT i.vin) * (SELECT recall_eur_per_vin FROM defect_alerts WHERE alert_id = 'ALERT-SIC-2026-01')
        FROM bommat_equi_installs i
        JOIN lineage l ON i.batch_code = l.batch_code
        """
    ).fetchone()
    conn.close()
    assert affected == 52
    assert pytest.approx(recall_eur, 0.01) == 96200.00


def test_obda_mappings_match_sql_and_ontology():
    g = _load_merged(include_abox=False)
    defined_terms = {
        str(s)
        for s in g.subjects(RDF.type, None)
        if isinstance(s, URIRef)
    }
    sql_text = (ROOT / "mappings" / "automotive-enterprise.sql").read_text(encoding="utf-8")
    sql_tables = set(re.findall(r"CREATE TABLE\s+([a-z0-9_]+)\s*\(", sql_text, flags=re.I))

    obda_text = (ROOT / "mappings" / "automotive-vkg.obda").read_text(encoding="utf-8")
    prefixes = dict(re.findall(r"^([a-z]+):\s+(http\S+)$", obda_text, flags=re.M))
    targets = re.findall(r"^target\s+(.+)$", obda_text, flags=re.M)
    sources = re.findall(r"^source\s+(.+)$", obda_text, flags=re.M)
    assert len(targets) >= 20
    assert len(targets) == len(sources)

    for src in sources:
        match = re.search(r"\bFROM\s+([a-z0-9_]+)", src, flags=re.I)
        assert match and match.group(1).lower() in sql_tables, f"Unknown table in OBDA source: {src}"

    for tgt in targets:
        for pfx, local in re.findall(r"\b(auto|ctx|agt):([A-Za-z_][A-Za-z0-9_]*)\b", tgt):
            if "{" in local:
                continue
            iri = prefixes[pfx] + local
            assert iri in defined_terms, f"OBDA references undefined ontology term: {pfx}:{local}"


def test_rdf12_artifact_present():
    text = RDF12_FILE.read_text(encoding="utf-8")
    assert "<<" in text and ">>" in text
    assert "Tier_LLMHypothesized" in text
    assert "Tier_SensorFused" in text
