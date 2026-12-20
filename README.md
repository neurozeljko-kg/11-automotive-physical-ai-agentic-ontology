# Automotive Physical AI & Agentic Control Ontology

[![OWL 2](https://img.shields.io/badge/OWL-2%20DL%20%2F%20RL-1f6feb.svg)](https://www.w3.org/TR/owl2-overview/)
[![BFO 2020](https://img.shields.io/badge/Upper%20Ontology-BFO%202020%20%7C%20IOF%20Core-2da44e.svg)](https://basic-formal-ontology.org/)
[![OntoClean](https://img.shields.io/badge/Meta--Ontology-OntoClean-0e8a16.svg)](https://en.wikipedia.org/wiki/OntoClean)
[![GraphDB](https://img.shields.io/badge/GraphDB-11.5.3-e36209.svg)](https://graphdb.ontotext.com/)
[![Ontop](https://img.shields.io/badge/OBDA-Ontop%205.5.0-6f42c1.svg)](https://ontop-vkg.org/)
[![SHACL-AF](https://img.shields.io/badge/Guardrails-SHACL%20%2F%20SHACL--AF-0969da.svg)](https://www.w3.org/TR/shacl/)
[![ODRL 2.2](https://img.shields.io/badge/Sovereignty-ODRL%202.2-bf3989.svg)](https://www.w3.org/TR/odrl-model/)
[![RDF-star](https://img.shields.io/badge/Evidence-RDF%201.2%20%2F%20RDF--star-57606a.svg)](https://w3c.github.io/rdf-star/)
[![SKOS](https://img.shields.io/badge/SKOS-DE%20%7C%20EN%20%7C%20FR%20%7C%20IT%20%7C%20CS%20%7C%20SR-d97706.svg)](https://www.w3.org/TR/skos-reference/)
[![EU 2023/1542](https://img.shields.io/badge/EU%20Battery%20Pass-2023%2F1542-003399.svg)](https://eur-lex.europa.eu/eli/reg/2023/1542/oj)
[![UN R155/R156](https://img.shields.io/badge/Type%20Approval-UN%20R155%20%2F%20R156-334155.svg)](https://unece.org/)
[![ISO 26262](https://img.shields.io/badge/Safety-ISO%2026262%20%7C%20SOTIF-b91c1c.svg)](https://www.iso.org/standard/68383.html)
[![Tests](https://img.shields.io/badge/pytest-23%20passed-2ea44f.svg)](./tests/test_ontology_suite.py)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776ab.svg)](https://www.python.org/)

A modular OWL 2 ontology, SHACL/SHACL-AF constraint and rule suite, Ontop 5.5.0 OBDA mapping layer, and deterministic ODRL 2.2 context compiler functioning as a **closed-loop semantic control plane** for automotive Physical AI fleets, multi-tier manufacturing supply chains, and multi-agent tool governance.

Instead of acting as a passive domain taxonomy, this ontology layer enforces runtime boundaries around LLM/VLA agents: reasoning happens inside scoped **DnS situations** (`ctx:SemanticContextSituation`), truth is tracked across **bitemporal axes** (physical valid time vs. epistemic belief time), conflicting sensor and agent assertions are audited with **RDF-star triple terms**, sensitive Catena-X AAS submodels are stripped before prompt construction via **ODRL 2.2**, and side-effecting **MCP tool invocations** pass pre-execution **SHACL-AF** gates.

---

## Why This Ontology Matters: Value & Practical Applicability

Large automotive organizations typically manage vehicle bills of materials, road-test telemetry, supplier defect notices, cybersecurity advisories, and compliance evidence in separate silos (PLM, SAP S/4HANA, MES, fleet lakes, and PDF/spreadsheet audits). When AI agents are placed on top of fragmented systems without a formal semantic contract, three failure modes appear immediately: **hallucinated safety conclusions**, **unauthorized tool execution on factories or fleets**, and **leakage of Tier-2/Tier-3 trade secrets into LLM prompts**.

### Core Engineering & Business Value

| Problem Space | Without a Formal Ontology Layer | With This Control Plane |
| :--- | :--- | :--- |
| **Incident-to-Supplier Root Cause** | Manual cross-team joins between fleet telemetry, MES builds, and VDA 4987 shipping notices (days to weeks) | Transitive batch lineage (`producedFromBatch / upstreamBatch*`) traces a road incident directly to a Tier-3 lot, affected VINs, CVE exposure, plant downtime (`EUR/min`), and recall cost (`EUR/VIN`) |
| **Safety & Homologation Defensibility** | Ad-hoc notes mixing when a part was installed with when an AI model inferred a fault | 4D bitemporality separates `ValidTimeInterval` (`As-Designed`/`As-Built`/`As-Maintained`/`As-Operated`) from `EpistemicTimeInterval` (`recordedAt`/`supersededAt`) for ISO 26262 and legal auditability |
| **Multi-Agent Execution Safety** | Prompt-level guardrails that an LLM can misinterpret or bypass | Deterministic SHACL/SHACL-AF gates validate capability match, blast radius, reversibility, distinct-approver quorum, and human sign-off before classifying an action as `Autonomous_Allow`, `DualAgent_Consensus`, `Escalate_HITL`, or `Hard_Block` |
| **Catena-X & Supplier IP Protection** | Passing raw AAS payloads or pricing/chemistry files into shared context windows | `src/context_compiler.py` enforces ODRL 2.2 prohibitions, BPNL regex rules, role clearance ranks, and transitive `prov:wasDerivedFrom+` taint tracking before returning a SHA-256-hashed JSON-LD slice |
| **AI Hallucination Containment** | Treating an LLM output with confidence `0.91` as equivalent to radar/V2X or audited evidence | Epistemic tiers (`Tier_LLMHypothesized` vs. `Tier_SensorFused` / `Tier_HILVerified` / `Tier_ThirdPartyAudited`) plus Dung-style defeat relations block low-trust or tainted claims from holding `Warranted` status |
| **Zero-Downtime Schema Evolution** | Renaming or splitting ontology IRIs breaks downstream prompts, SPARQL queries, and MCP contracts | Versioned releases (`1.0.0` -> `1.1.0` -> `2.0.0`), `owl:deprecated`, `dcterms:isReplacedBy`, sunset dates, and machine-readable migration rules (`ExactRenameRule`, `ClassSplitRule`, `ClassMergeRule`) preserve continuity |

### Practical Deployment Scenarios

- **OEM Engineering & Quality (Munich, Ingolstadt, Dingolfing, Stuttgart, Berlin-Brandenburg):** Connecting shadow-mode or production fleet edge cases (SOTIF ISO 21448 / OpenODD) to SAP `MATMAS`/`BOMMAT`/`EQUI` build states and VDA 4987 batch trees to isolate recall candidates and quantify line-halt exposure.
- **Tier-1 / Tier-2 / Tier-3 Suppliers:** Exposing EU Battery Passport disclosures (Reg. EU 2023/1542) and PCF metrics across Catena-X AAS submodels while keeping proprietary cell-chemistry recipes and unit pricing invisible to external or downstream AI agents.
- **Homologation, CSMS & Release Engineering:** Pre-flight gating of OTA software packages under UN R156 (`RXSWIN` type-approval impact), UN R155 (`CVSS >= 7.0` vulnerability blocking), and ISO 26262 (`ASIL_D` evidence verification).
- **Enterprise AI / Agentic Platform Teams:** Using `src/context_compiler.py` and `shacl/01..05` as a deterministic middleware contract between knowledge graphs, GraphRAG retrieval (6-language SKOS grounding), MCP tool servers, and A2A multi-agent orchestrators.
- **Internal Audit & Regulatory Readiness:** Generating reproducible SHA-256 context digests, SHACL conformance reports, and conflict logs separating third-party audited evidence from self-declared supplier statements.

---

## Architecture Overview

```mermaid
flowchart TB
    subgraph ONT["Modular OWL 2 TBox (1,777 base triples | 310 unique schema terms)"]
        M1["01-upper-bfo-iof-context.ttl<br/>176 triples · BFO 2020 · IOF Core · DnS · 4D Bitemporal · OntoClean"]
        M2["02-automotive-physical-ai-domain.ttl<br/>481 triples · VIN · 4D BOM · OpenODD · SOTIF · Battery Pass · UN R155/156 · QUDT"]
        M3["03-agentic-llm-mcp-control.ttl<br/>517 triples · Agents · MCP Tools · A2A · ODRL 2.2 · Epistemic Tiers · Taint"]
        M4["04-skos-multilingual-grounding.ttl<br/>371 triples · 6-Language SKOS (DE/EN/FR/IT/CS/SR) · Crosswalks"]
        M5["05-evolution-v1-to-v2-bridge.ttl<br/>232 triples · Release Lineage · Deprecations · Rename / Split / Merge"]
    end

    subgraph DATA["Data & Virtualization Layer"]
        DB[("SQLite Enterprise DB<br/>14 tables · 520 VINs · 4 Plants · 6 Suppliers · VDA 4987 · CVE · OTA")]
        OBDA["Ontop 5.5.0 OBDA<br/>25 mapping declarations (automotive-vkg.obda)"]
        ABOX["data/golden-closed-loop-abox.ttl<br/>563 triples (Merged Graph: 2,340 triples)"]
        RDF12["data/epistemic-evidence-rdf12.ttl<br/>Native RDF-star Triple-Term Evidence"]
    end

    subgraph GOV["Validation, Reasoning & Runtime Control"]
        GDB["GraphDB 11.5.3<br/>SPARQL · SPARQL-star · Visual Graph"]
        SHACL["SHACL + SHACL-AF<br/>6 shape & rule modules"]
        CC["src/context_compiler.py<br/>ODRL 2.2 Filter · Taint Propagation · SHA-256 JSON-LD"]
        CI["pytest + pyshacl + rdflib<br/>23 passed · .github/workflows/ci.yml"]
    end

    M2 --> M1
    M3 --> M1
    M3 --> M2
    M4 --> M3
    M5 --> M4

    DB --> OBDA
    OBDA -. "Virtual Repository Target" .-> GDB
    ONT --> GDB
    ABOX --> GDB
    RDF12 --> GDB

    ONT --> SHACL
    ABOX --> SHACL
    SHACL --> CC
    SHACL --> CI
    CC --> CI
```

### Closed-Loop Execution Sequence

```mermaid
sequenceDiagram
    participant Fleet as FleetPhysicalAIAgent
    participant Trace as SupplierTraceabilityAgent
    participant Hom as HomologationUNR156Agent
    participant ODRL as ContextCompiler (ODRL 2.2)
    participant Guard as SHACL / SHACL-AF Gates
    participant Fac as FactoryExecutionAgent
    participant HITL as Chief Safety Officer (HITL)

    Fleet->>Guard: Report Incident_01_ThermalSOTIF + VLA claim (conf 0.91)
    Note over Fleet,Guard: SensorFused claim (conf 0.96, SOTIF report) rebuts VLA claim -> Defeated
    Fleet->>Trace: A2A Handoff (mTLS, SemanticContextSlice + sha256 hash)
    Trace->>Trace: Traverse producedFromBatch / upstreamBatch* -> BATCH-T3-SIC-2026Q4
    Trace->>Guard: sap.quarantine_supplier_batch (quorum=2)
    Guard-->>Trace: DualAgent_Consensus (2 distinct approvers)
    Trace->>Hom: A2A Handoff (affected VINs + CVE-2026-48102)
    Hom->>ODRL: Request Catena-X AAS slice (BPNL00000000OEM1)
    ODRL-->>Hom: ALLOW BatteryPass & PCF | REDACT CellChemistry & Pricing
    Hom->>Guard: sums.push_ota_software_package (changesTypeApproval=true, CVSS 8.6)
    Guard-->>Hom: Hard_Block (UN R156 BlockOTA / RXSWIN re-homologation required)
    Hom->>Fac: A2A Handoff (line containment request)
    Fac->>HITL: mes.halt_production_line (High blast radius)
    HITL-->>Fac: Escalate_HITL approved
```

### Module Dependency Graph (`owl:imports`)

```mermaid
flowchart LR
    M1["M1: upper-bfo-iof-context"]
    M2["M2: automotive-physical-ai-domain"]
    M3["M3: agentic-llm-mcp-control"]
    M4["M4: skos-multilingual-grounding"]
    M5["M5: evolution-v1-to-v2-bridge"]

    M2 -->|"imports"| M1
    M3 -->|"imports"| M1
    M3 -->|"imports"| M2
    M4 -->|"imports"| M3
    M5 -->|"imports"| M4
```

---

## GraphDB 11.5.3 Views

Rendered in **GraphDB 11.5.3** (`RDF4J 5.3.1-jakarta`, `Connectors 16.8.3`, `Ontop 5.5.0`, `Workbench 3.5.3`) from repository `automotive-physical-ai`.

### 1. Closed-Loop Traceability (Incident to Tier-3 Batch, Battery Passport, and OTA Gate)

Traces `Incident_01_ThermalSOTIF` across `VIN_001`, `Munich Main Plant`, `Inverter_VIN001`, `SiC_Die_VIN001`, `Batch_T1_Inv_2026W49`, and `Batch_T3_SiC_2026Q4` (`NordSemiconductor SiC AG`, `CVE_2026_48102`, thermal cracking defect), alongside `BatteryPassport_VIN001` (`AllowRelease`) and `OTA_Inverter_Hotfix_01` (`SW_INV_4_2_1` -> `BlockOTA_ReHomologationRequired`).

![Closed-loop incident, Tier-3 batch lineage, Battery Passport, and OTA gate graph in GraphDB 11.5.3](./graphdb-closed-loop.png)

### 2. Multi-Agent Control Plane (A2A Handoffs, MCP Guardrails, and ODRL 2.2 Policy)

Shows the **ODRL 2.2 context-window policy** (`Policy_CatenaX_ContextWindow_v1` with `permission`, `prohibition`, and `obligation` rules over Catena-X AAS submodels and `Slice_Incident_01`), **taint lineage** (`SM_CellChemistry_Secret` -> `Claim_T3_BatterySelfDecl` rebutted by `Claim_ThirdParty_BatteryAudit`), the **A2A handoff chain**, and all four **MCP governance outcomes** (`Autonomous_Allow`, `DualAgent_Consensus`, `Escalate_HITL`, `Hard_Block`).

![Multi-agent A2A handoffs, MCP governance decisions, and ODRL 2.2 policy graph in GraphDB 11.5.3](./graphdb-agentic-governance.png)

### 3. RDF 1.2 / RDF-star Epistemic Conflict & Provenance Projection

Graph projection of the four RDF-star triple-term statements in `data/epistemic-evidence-rdf12.ttl` (queried via `sparql/cq2-rdf12-sparqlstar.rq` in `0.1s` in GraphDB 11.5.3): `Tier_SensorFused` (`ISO 21448 SOTIF Black-Ice VRU Validation Report`) and `Tier_ThirdPartyAudited` (`UN R155 CSMS Third-Party Audit`) hold `Warranted`, `Tier_LLMHypothesized` (`ODD_ClearRoad`) is `Defeated`, and `Tier_SelfDeclared` (`recycledCobaltPct 18.5`) is `Contested` with derivation from `SM_CellChemistry_Secret`.

![RDF-star epistemic claims, conflict status, provenance evidence, and tainted source projection in GraphDB 11.5.3](./graphdb-rdf12-query.png)

---

## Complete Variable & Schema Inventory

### Graphical Overview of Vocabulary Distribution

```mermaid
flowchart LR
    subgraph TOTAL["Total Declared Entities across M1-M5: 389 (310 unique schema terms + 79 individuals)"]
        C["Classes: 121<br/>M1: 28 | M2: 48 | M3: 32 | M4: 4 | M5: 9"]
        OP["Object Properties: 121<br/>M1: 13 | M2: 35 | M3: 48 | M4: 17 | M5: 8"]
        DP["Datatype Properties: 50<br/>M1: 6 | M2: 22 | M3: 15 | M4: 2 | M5: 5"]
        AP["Annotation Properties: 18 unique (19 decl.)<br/>M1: 7 | M4: 8 | M5: 4 (skos:changeNote shared)"]
        NI["Named Individuals: 79<br/>M2: 19 | M3: 29 | M4: 18 | M5: 13"]
    end
```

### Summary Matrix by Module

| Module | Triples | Classes | Object Props | Data Props | Annotation Props | Individuals | Primary Namespaces |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `01-upper-bfo-iof-context.ttl` | 176 | 28 | 13 | 6 | 7 | 0 | `ctx:`, `bfo:`, `iof:`, `oc:`, `dcterms:`, `skos:` |
| `02-automotive-physical-ai-domain.ttl` | 481 | 48 | 35 | 22 | 0 | 19 | `auto:`, `qudt:`, `cx:` |
| `03-agentic-llm-mcp-control.ttl` | 517 | 32 | 48 | 15 | 0 | 29 | `agt:`, `odrl:`, `prov:` |
| `04-skos-multilingual-grounding.ttl` | 371 | 4 | 17 | 2 | 8 | 18 | `skg:`, `skos:` |
| `05-evolution-v1-to-v2-bridge.ttl` | 232 | 9 | 8 | 5 | 4 | 13 | `evo:`, `auto:` (v1/v2 stubs) |
| **Base Ontology Total** | **1,777** | **121** | **121** | **50** | **18 unique (19 decl.)** | **79** | + `563` triples in `golden-closed-loop-abox.ttl` = **2,340** |

> `skos:changeNote` is declared in both Module 1 and Module 4 (`19` declarations, `18` unique annotation property IRIs). Module 5 counts include the 2 deprecated `auto:*` class stubs (`auto:CoarseSafetyLevel`, `auto:LegacyBatteryCertBundle`) and 1 v2 individual stub (`auto:UNR156_RXSWIN_UpdateBlock`).

---

### Module 1 — Upper Ontology, DnS Context, 4D Bitemporal & OntoClean (`01-upper-bfo-iof-context.ttl`)

#### Classes (28)

| Group | Term | Superclass | Role |
| :--- | :--- | :--- | :--- |
| `ctx:` Context & Time (7) | `ctx:EpistemicAssertionEvent` | `bfo:BFO_0000015` | Process recording when an assertion entered or exited belief history |
| `ctx:` | `ctx:EpistemicTimeInterval` | `bfo:BFO_0000008` | Temporal region carrying `recordedAt` / `supersededAt` |
| `ctx:` | `ctx:FunctionalAgentRole` | `bfo:BFO_0000023` | Base role for human supervisors and autonomous AI agents |
| `ctx:` | `ctx:SemanticContextDescription` | `iof:InformationContentEntity` | DnS schema/description constraining a situation (e.g., ODD, slot schema) |
| `ctx:` | `ctx:SemanticContextSituation` | `bfo:BFO_0000015` | Reified contextual frame bounding agent reasoning |
| `ctx:` | `ctx:SemanticContextSlice` | `iof:InformationContentEntity` | Immutable prompt/sub-graph package with hash and token budget |
| `ctx:` | `ctx:ValidTimeInterval` | `bfo:BFO_0000008` | Temporal region carrying `validFrom` / `validTo` |
| `bfo:` BFO 2020 (12) | `bfo:BFO_0000001` | — | Entity (root) |
| `bfo:` | `bfo:BFO_0000002` | `bfo:BFO_0000001` | Continuant |
| `bfo:` | `bfo:BFO_0000003` | `bfo:BFO_0000001` | Occurrent |
| `bfo:` | `bfo:BFO_0000004` | `bfo:BFO_0000002` | Independent continuant |
| `bfo:` | `bfo:BFO_0000008` | `bfo:BFO_0000003` | Temporal region |
| `bfo:` | `bfo:BFO_0000015` | `bfo:BFO_0000003` | Process |
| `bfo:` | `bfo:BFO_0000019` | `bfo:BFO_0000020` | Quality |
| `bfo:` | `bfo:BFO_0000020` | `bfo:BFO_0000002` | Specifically dependent continuant |
| `bfo:` | `bfo:BFO_0000023` | `bfo:BFO_0000020` | Role |
| `bfo:` | `bfo:BFO_0000029` | `bfo:BFO_0000004` | Site |
| `bfo:` | `bfo:BFO_0000031` | `bfo:BFO_0000002` | Generically dependent continuant |
| `bfo:` | `bfo:BFO_0000040` | `bfo:BFO_0000004` | Material entity |
| `iof:` IOF Core (9) | `iof:Assembly` | `iof:MaterialArtifact` | Multi-part physical assembly |
| `iof:` | `iof:DesignSpecification` | `iof:InformationContentEntity` | Engineering design blueprint |
| `iof:` | `iof:EngineeredSystem` | `iof:MaterialArtifact` | Integrated physical/cyber-physical system |
| `iof:` | `iof:InformationContentEntity` | `bfo:BFO_0000031` | Non-physical information artifact |
| `iof:` | `iof:ManufacturingProcess` | `bfo:BFO_0000015` | Production/assembly process |
| `iof:` | `iof:MaterialArtifact` | `bfo:BFO_0000040` | Manufactured physical item |
| `iof:` | `iof:Organization` | `bfo:BFO_0000040` | Legal/operational organization |
| `iof:` | `iof:RequirementSpecification` | `iof:InformationContentEntity` | Requirement or regulatory specification |
| `iof:` | `iof:SupplierRole` | `bfo:BFO_0000023` | Supply-chain role borne by an organization |

#### Object Properties (13)

| Property | Domain | Range | Purpose |
| :--- | :--- | :--- | :--- |
| `ctx:assertedInEvent` | `bfo:BFO_0000001` | `ctx:EpistemicAssertionEvent` | Links an entity to the event asserting it |
| `ctx:definesContextSlice` | `ctx:SemanticContextDescription` | `ctx:SemanticContextSlice` | Connects a schema/ODD envelope to its materialized slice |
| `ctx:hasContextSetting` | `ctx:SemanticContextSituation` | `bfo:BFO_0000001` | Entities participating in a reified situation |
| `ctx:hasEpistemicTime` | `ctx:EpistemicAssertionEvent` | `ctx:EpistemicTimeInterval` | Binds belief-time bounds to an assertion event |
| `ctx:hasPart` | `bfo:BFO_0000040` | `bfo:BFO_0000040` | Mereological whole-to-part relation |
| `ctx:hasRole` | `bfo:BFO_0000004` | `bfo:BFO_0000023` | Bearer-to-role assignment |
| `ctx:hasValidTime` | — | `ctx:ValidTimeInterval` | Binds physical validity interval |
| `ctx:includesEntityInSlice` | `ctx:SemanticContextSlice` | `bfo:BFO_0000001` | Explicit membership of entities in a prompt slice |
| `ctx:isPartOf` | `bfo:BFO_0000040` | `bfo:BFO_0000040` | Inverse mereological relation |
| `ctx:isSatisfiedBySituation` | `ctx:SemanticContextDescription` | `ctx:SemanticContextSituation` | DnS description-to-situation inverse |
| `ctx:realizedInProcess` | `bfo:BFO_0000023` | `bfo:BFO_0000015` | Role realization in a process |
| `ctx:satisfiesDescription` | `ctx:SemanticContextSituation` | `ctx:SemanticContextDescription` | DnS situation-to-description link |
| `ctx:supersedesAssertion` | `ctx:EpistemicAssertionEvent` | `ctx:EpistemicAssertionEvent` | Belief-revision chain across assertion events |

#### Datatype Properties (6) & Annotation Properties (7)

| Type | Property | Domain | Range / Value | Purpose |
| :--- | :--- | :--- | :--- | :--- |
| Data | `ctx:contextHash` | `ctx:SemanticContextSlice` | `xsd:string` | Canonical `sha256:...` slice digest |
| Data | `ctx:recordedAt` | `ctx:EpistemicTimeInterval` | `xsd:dateTime` | Timestamp when assertion was recorded |
| Data | `ctx:supersededAt` | `ctx:EpistemicTimeInterval` | `xsd:dateTime` | Timestamp when assertion was superseded |
| Data | `ctx:validFrom` | `ctx:ValidTimeInterval` | `xsd:dateTime` | Start of real-world validity |
| Data | `ctx:validTo` | `ctx:ValidTimeInterval` | `xsd:dateTime` | End of real-world validity |
| Data | `ctx:versionTag` | — | `xsd:string` | Generic module/entity version label |
| Annot. | `ctx:introducedInVersion` | — | literal | Version introducing a class or individual |
| Annot. | `oc:dependence` | — | literal | OntoClean dependence tag (`+D` / `-D`) |
| Annot. | `oc:identity` | — | literal | OntoClean identity tag (`+O` / `+I` / `-I`) |
| Annot. | `oc:rigidity` | — | literal | OntoClean rigidity tag (`+R` / `-R` / `~R`) |
| Annot. | `oc:unity` | — | literal | OntoClean unity tag (`+U` / `-U` / `~U`) |
| Annot. | `dcterms:isReplacedBy` | — | IRI | Replacement target for deprecated terms |
| Annot. | `skos:changeNote` | — | literal | Human-readable change log entry |

---

### Module 2 — Automotive Physical AI, Supply Chain & Compliance (`02-automotive-physical-ai-domain.ttl`)

#### Classes (48)

| Domain Group | Classes |
| :--- | :--- |
| **Vehicles, BOM & Situations (12)** | `auto:Vehicle` (`iof:EngineeredSystem`), `auto:BatteryElectricVehicle` (`auto:Vehicle`), `auto:RecallCandidateVehicle` (`auto:Vehicle`), `auto:BOMConfiguration` (`iof:InformationContentEntity`), `auto:AsDesignedBOM` (`auto:BOMConfiguration`, `iof:DesignSpecification`), `auto:AsBuiltBOM`, `auto:AsMaintainedBOM`, `auto:AsOperatedBOM` (`auto:BOMConfiguration`), `auto:AssemblySlotSchema` (`ctx:SemanticContextDescription`), `auto:PartInstallationSituation` (`ctx:SemanticContextSituation`), `auto:PhysicalAIIncidentSituation` (`ctx:SemanticContextSituation`), `auto:OpenODDEnvelope` (`ctx:SemanticContextDescription`) |
| **Hardware, Batches & Software (9)** | `auto:TractionBatteryPack` (`iof:Assembly`), `auto:BatteryCellModule` (`iof:Assembly`), `auto:PowerInverter` (`iof:Assembly`), `auto:SemiconductorComponent` (`iof:MaterialArtifact`), `auto:ElectronicControlUnit` (`iof:EngineeredSystem`), `auto:SensorSuite` (`iof:EngineeredSystem`), `auto:ComponentBatch` (`bfo:BFO_0000040`), `auto:SoftwarePackage` (`iof:InformationContentEntity`), `auto:RXSWINRecord` (`iof:InformationContentEntity`) |
| **Manufacturing, Orgs & Roles (10)** | `auto:OEMOrganization` (`iof:Organization`), `auto:SupplierOrganization` (`iof:Organization`), `auto:RegulatoryAuthority` (`iof:Organization`), `auto:ProductionPlant` (`bfo:BFO_0000029`), `auto:ProductionLine` (`iof:EngineeredSystem`), `auto:DataSpaceParticipantRole` (`bfo:BFO_0000023`), `auto:Tier1SupplierRole` (`iof:SupplierRole`), `auto:Tier2SupplierRole` (`iof:SupplierRole`), `auto:Tier3SupplierRole` (`iof:SupplierRole`), `auto:FleetDeploymentMode` (`iof:InformationContentEntity`) |
| **Compliance, Safety, Defects & OTA (10)** | `auto:ASILLevel`, `auto:ComplianceGateDecision`, `auto:BatteryPassport`, `auto:QualityDefectAlert`, `auto:CyberVulnerabilityCVE`, `auto:VerificationEvidence`, `auto:ISO26262SafetyCase`, `auto:SOTIFValidationReport`, `auto:UNR155CSMSAssessment` (all ICE/Evidence), `auto:OTAUpdateDeployment` (`bfo:BFO_0000015`), `auto:ShadowModeEvaluation` (`bfo:BFO_0000015`) *(11 items total when including `ShadowModeEvaluation`)* |
| **Catena-X AAS & QUDT (6)** | `cx:AssetAdministrationShell` (`iof:InformationContentEntity`), `auto:CatenaXAssetTwin` (`cx:AssetAdministrationShell`), `auto:AASSubmodel` (`iof:InformationContentEntity`), `qudt:QuantityKind`, `qudt:QuantityValue`, `qudt:Unit` (`iof:InformationContentEntity`) |

*(Check: 12 + 9 + 10 + 11 + 6 = 48 classes.)*

#### Object Properties (35)

| Category | Property | Domain | Range |
| :--- | :--- | :--- | :--- |
| **BOM & Lineage (10)** | `auto:affectedByBatch` | `iof:MaterialArtifact` | `auto:ComponentBatch` |
| | `auto:derivedFromBatch` | `iof:MaterialArtifact` | `auto:ComponentBatch` |
| | `auto:producedFromBatch` | `iof:MaterialArtifact` | `auto:ComponentBatch` |
| | `auto:upstreamBatch` | `auto:ComponentBatch` | `auto:ComponentBatch` |
| | `auto:suppliedBy` | `auto:ComponentBatch` | `auto:SupplierOrganization` |
| | `auto:hasBOMConfiguration` | `auto:Vehicle` | `auto:BOMConfiguration` |
| | `auto:hasHostVehicle` | `auto:PartInstallationSituation` | `auto:Vehicle` |
| | `auto:hasInstalledPart` | `auto:PartInstallationSituation` | `iof:MaterialArtifact` |
| | `auto:hasSubComponent` | `iof:MaterialArtifact` | `iof:MaterialArtifact` |
| | `auto:isSubComponentOf` | `iof:MaterialArtifact` | `iof:MaterialArtifact` |
| **Defects & CVEs (6)** | `auto:exposedToCVE` | `iof:MaterialArtifact` | `auto:CyberVulnerabilityCVE` |
| | `auto:exposedToDefect` | `iof:MaterialArtifact` | `auto:QualityDefectAlert` |
| | `auto:hasBatchCVE` | `auto:ComponentBatch` | `auto:CyberVulnerabilityCVE` |
| | `auto:hasBatchDefect` | `auto:ComponentBatch` | `auto:QualityDefectAlert` |
| | `auto:hasSoftwareCVE` | `auto:SoftwarePackage` | `auto:CyberVulnerabilityCVE` |
| | `auto:triggersDefectAlert` | `auto:PhysicalAIIncidentSituation` | `auto:QualityDefectAlert` |
| **Plant, Fleet & Incident (6)** | `auto:hasProductionLine` | `auto:ProductionPlant` | `auto:ProductionLine` |
| | `auto:manufacturedAtPlant` | `auto:Vehicle` | `auto:ProductionPlant` |
| | `auto:operatedByOEM` | `auto:ProductionPlant` | `auto:OEMOrganization` |
| | `auto:hasDeploymentMode` | `auto:Vehicle` | `auto:FleetDeploymentMode` |
| | `auto:involvesVehicle` | `auto:PhysicalAIIncidentSituation` | `auto:Vehicle` |
| | `auto:operatesInODD` | `auto:PhysicalAIIncidentSituation` | `auto:OpenODDEnvelope` |
| **Software, OTA & Compliance (7)** | `auto:hasASILLevel` | — | `auto:ASILLevel` |
| | `auto:hasComplianceDecision` | — | `auto:ComplianceGateDecision` |
| | `auto:hasRXSWIN` | `auto:SoftwarePackage` | `auto:RXSWINRecord` |
| | `auto:runsSoftware` | `iof:MaterialArtifact` | `auto:SoftwarePackage` |
| | `auto:supportedByEvidence` | — | `auto:VerificationEvidence` |
| | `auto:targetsSoftware` | `auto:OTAUpdateDeployment` | `auto:SoftwarePackage` |
| | `auto:targetsVehicle` | `auto:OTAUpdateDeployment` | `auto:Vehicle` |
| **Catena-X & Battery (3)** | `auto:hasAssetTwin` | `iof:MaterialArtifact` | `auto:CatenaXAssetTwin` |
| | `auto:hasSubmodel` | `cx:AssetAdministrationShell` | `auto:AASSubmodel` |
| | `auto:hasBatteryPassport` | `auto:TractionBatteryPack` | `auto:BatteryPassport` |
| **QUDT (3)** | `auto:hasQuantityKind` | `qudt:QuantityValue` | `qudt:QuantityKind` |
| | `auto:hasQuantityValue` | — | `qudt:QuantityValue` |
| | `auto:hasUnit` | `qudt:QuantityValue` | `qudt:Unit` |

#### Datatype Properties (22)

| Property | Domain | Range | Purpose |
| :--- | :--- | :--- | :--- |
| `auto:aasGlobalAssetId` | `cx:AssetAdministrationShell` | `xsd:string` | Catena-X AAS global asset UUID |
| `auto:batchCode` | `auto:ComponentBatch` | `xsd:string` | Manufacturing lot/batch identifier |
| `auto:batteryPassportId` | `auto:BatteryPassport` | `xsd:string` | `urn:cx:bp:CC:OEM:YYYY:NNNNNN` URI |
| `auto:bpnCode` | `iof:Organization` | `xsd:string` | Catena-X Business Partner Number (`BPNL...`) |
| `auto:changesTypeApproval` | `auto:OTAUpdateDeployment` | `xsd:boolean` | UN R156 type-approval impact flag |
| `auto:cveId` | `auto:CyberVulnerabilityCVE` | `xsd:string` | CVE identifier string |
| `auto:cvssScore` | `auto:CyberVulnerabilityCVE` | `xsd:decimal` | CVSS base score (0.0–10.0) |
| `auto:estimatedRecallCostEurPerVin` | `auto:QualityDefectAlert` | `xsd:decimal` | Recall cost impact per VIN (EUR) |
| `auto:lineDowntimeCostEurPerMin` | `auto:ProductionLine` | `xsd:decimal` | Production line halt cost (EUR/min) |
| `auto:numericValue` | `qudt:QuantityValue` | `xsd:decimal` | Typed measurement scalar |
| `auto:partNumber` | `iof:MaterialArtifact` | `xsd:string` | SAP `MATMAS` part number |
| `auto:pcfKgCO2ePerKWh` | `auto:BatteryPassport` | `xsd:decimal` | Product Carbon Footprint intensity |
| `auto:recycledCobaltPct` | `auto:BatteryPassport` | `xsd:decimal` | Recycled cobalt share (%) |
| `auto:recycledLithiumPct` | `auto:BatteryPassport` | `xsd:decimal` | Recycled lithium share (%) |
| `auto:recycledNickelPct` | `auto:BatteryPassport` | `xsd:decimal` | Recycled nickel share (%) |
| `auto:rxswinCode` | `auto:RXSWINRecord` | `xsd:string` | UN R156 RXSWIN identifier |
| `auto:sapBomRevision` | `auto:BOMConfiguration` | `xsd:string` | SAP BOM/EQUI revision tag |
| `auto:serialNumber` | `iof:MaterialArtifact` | `xsd:string` | Serialized part identifier |
| `auto:stateOfHealthPct` | `auto:BatteryPassport` | `xsd:decimal` | Battery State of Health (%) |
| `auto:submodelSemanticId` | `auto:AASSubmodel` | `xsd:string` | Catena-X SAMM semantic ID URN |
| `auto:vinCode` | `auto:Vehicle` | `xsd:string` | Vehicle Identification Number |
| `auto:vssSignalPath` | `auto:PhysicalAIIncidentSituation` | `xsd:string` | COVESA VSS dot-notation signal path |

#### Named Individuals (19)

| Controlled Vocabulary | Individuals |
| :--- | :--- |
| `auto:ASILLevel` (5) | `auto:ASIL_QM`, `auto:ASIL_A`, `auto:ASIL_B`, `auto:ASIL_C`, `auto:ASIL_D` |
| `auto:ComplianceGateDecision` (4) | `auto:AllowRelease`, `auto:HoldHomologation`, `auto:RecallRequired`, `auto:BlockOTA_ReHomologationRequired` *(deprecated in M5)* |
| `auto:FleetDeploymentMode` (3) | `auto:ProductionFleet`, `auto:ShadowMode`, `auto:ValidationHIL` |
| `qudt:QuantityKind` (3) | `auto:CarbonFootprintIntensity`, `auto:Temperature`, `auto:Velocity` |
| `qudt:Unit` (4) | `auto:DEG_CELSIUS`, `auto:KG_CO2E_PER_KWH`, `auto:KM_PER_HR`, `auto:M_PER_SEC` |

---

### Module 3 — Agentic Control Plane, MCP, A2A, ODRL 2.2 & Epistemic Tiers (`03-agentic-llm-mcp-control.ttl`)

#### Classes (32)

| Group | Classes |
| :--- | :--- |
| **Agents & Roles (9)** | `agt:AIAgent` (`bfo:BFO_0000040`), `agt:AIAgentRole` (`ctx:FunctionalAgentRole`), `agt:HumanSupervisorRole` (`ctx:FunctionalAgentRole`), `agt:CyberSecurityCSMSAgentRole`, `agt:DataGovernanceODRLAgentRole`, `agt:FactoryExecutionAgentRole`, `agt:FleetPhysicalAIAgentRole`, `agt:HomologationUNR156AgentRole`, `agt:SupplierTraceabilityAgentRole` (all `agt:AIAgentRole`) |
| **MCP Tools & A2A Handoffs (9)** | `agt:MCPToolSpecification`, `agt:MCPToolInvocation` (`bfo:BFO_0000015`), `agt:AgentCapability`, `agt:ToolPrecondition`, `agt:ToolPostEffect`, `agt:ToolFrameInvariant`, `agt:A2AHandoffProtocol`, `agt:A2AHandoffEvent` (`bfo:BFO_0000015`), `agt:PromptCompilationEvent` (`bfo:BFO_0000015`) |
| **Governance & Epistemic Enumerations (8)** | `agt:ActionGovernanceDecision`, `agt:AutonomyTier`, `agt:BlastRadiusLevel`, `agt:ReversibilityClass`, `agt:SecurityClassification`, `agt:EpistemicClaim`, `agt:EpistemicTier`, `agt:ArgumentationStatus` |
| **ODRL 2.2 Policy Layer (6)** | `agt:ContextWindowPolicy` (`odrl:Policy`), `odrl:Policy`, `odrl:Rule`, `odrl:Permission`, `odrl:Prohibition`, `odrl:Duty` |

#### Object Properties (48)

| Category | Property | Domain | Range |
| :--- | :--- | :--- | :--- |
| **Agent, Capability & Handoff (9)** | `agt:allowedHandoffTarget` | `ctx:FunctionalAgentRole` | `ctx:FunctionalAgentRole` |
| | `agt:approvedByAgent` | `agt:MCPToolInvocation` | `bfo:BFO_0000004` |
| | `agt:executedByAgent` | `agt:MCPToolInvocation` | `agt:AIAgent` |
| | `agt:exposesTool` | `agt:AIAgent` | `agt:MCPToolSpecification` |
| | `agt:handoffFromAgent` | `agt:A2AHandoffEvent` | `agt:AIAgent` |
| | `agt:handoffToAgent` | `agt:A2AHandoffEvent` | `agt:AIAgent` |
| | `agt:hasCapability` | `agt:AIAgent` | `agt:AgentCapability` |
| | `agt:transfersContextSlice` | `agt:A2AHandoffEvent` | `ctx:SemanticContextSlice` |
| | `agt:usesHandoffProtocol` | `agt:A2AHandoffEvent` | `agt:A2AHandoffProtocol` |
| **MCP Tool Semantics (11)** | `agt:hasBlastRadiusCap` | `agt:MCPToolSpecification` | `agt:BlastRadiusLevel` |
| | `agt:hasCompensatingTool` | `agt:MCPToolSpecification` | `agt:MCPToolSpecification` |
| | `agt:hasGovernanceDecision` | `agt:MCPToolInvocation` | `agt:ActionGovernanceDecision` |
| | `agt:hasPostEffect` | `agt:MCPToolSpecification` | `agt:ToolPostEffect` |
| | `agt:hasPrecondition` | `agt:MCPToolSpecification` | `agt:ToolPrecondition` |
| | `agt:hasReversibility` | `agt:MCPToolSpecification` | `agt:ReversibilityClass` |
| | `agt:invokesTool` | `agt:MCPToolInvocation` | `agt:MCPToolSpecification` |
| | `agt:operatesOnContextSlice` | `agt:MCPToolInvocation` | `ctx:SemanticContextSlice` |
| | `agt:preservesInvariant` | `agt:MCPToolSpecification` | `agt:ToolFrameInvariant` |
| | `agt:requiresAutonomyTier` | `agt:MCPToolSpecification` | `agt:AutonomyTier` |
| | `agt:requiresCapability` | `agt:MCPToolSpecification` | `agt:AgentCapability` |
| **Epistemic Claims & Argumentation (12)** | `agt:aboutSituation` | `agt:EpistemicClaim` | `ctx:SemanticContextSituation` |
| | `agt:attacksClaim` | `agt:EpistemicClaim` | `agt:EpistemicClaim` |
| | `agt:claimAssertedBy` | `agt:EpistemicClaim` | `bfo:BFO_0000004` |
| | `agt:claimGroundedInEvidence` | `agt:EpistemicClaim` | `auto:VerificationEvidence` |
| | `agt:claimMadeInEvent` | `agt:EpistemicClaim` | `ctx:EpistemicAssertionEvent` |
| | `agt:hasArgumentationStatus` | `agt:EpistemicClaim` | `agt:ArgumentationStatus` |
| | `agt:hasEpistemicTier` | `agt:EpistemicClaim` | `agt:EpistemicTier` |
| | `agt:rebutsClaim` | `agt:EpistemicClaim` | `agt:EpistemicClaim` |
| | `agt:strictlyOutranksTier` | `agt:EpistemicTier` | `agt:EpistemicTier` |
| | `agt:supportsClaim` | `agt:EpistemicClaim` | `agt:EpistemicClaim` |
| | `agt:underminesClaim` | `agt:EpistemicClaim` | `agt:EpistemicClaim` |
| | `prov:wasDerivedFrom` | — | — |
| **ODRL 2.2, Clearance & Taint (16)** | `agt:appliesToAgentRole` | `odrl:Rule` | `ctx:FunctionalAgentRole` |
| | `agt:appliesToClassification` | `odrl:Rule` | `agt:SecurityClassification` |
| | `agt:baseClassification` | — | `agt:SecurityClassification` |
| | `agt:compiledContextSlice` | `agt:PromptCompilationEvent` | `ctx:SemanticContextSlice` |
| | `agt:compiledForAgent` | `agt:PromptCompilationEvent` | `agt:AIAgent` |
| | `agt:derivedFromTaintedSource` | — | — |
| | `agt:dominatesClassification` | `agt:SecurityClassification` | `agt:SecurityClassification` |
| | `agt:enforcesPolicy` | `agt:PromptCompilationEvent` | `agt:ContextWindowPolicy` |
| | `agt:governsContextSlice` | `agt:ContextWindowPolicy` | `ctx:SemanticContextSlice` |
| | `agt:hasEffectiveTaintFrom` | — | `agt:SecurityClassification` |
| | `agt:maxClearedClassification` | `ctx:FunctionalAgentRole` | `agt:SecurityClassification` |
| | `odrl:assignee` | `odrl:Rule` | `bfo:BFO_0000004` |
| | `odrl:obligation` | `odrl:Policy` | `odrl:Duty` |
| | `odrl:permission` | `odrl:Policy` | `odrl:Permission` |
| | `odrl:prohibition` | `odrl:Policy` | `odrl:Prohibition` |
| | `odrl:target` | `odrl:Rule` | `bfo:BFO_0000001` |

#### Datatype Properties (15)

| Property | Domain | Range | Purpose |
| :--- | :--- | :--- | :--- |
| `agt:allowedBPNPattern` | `odrl:Rule` | `xsd:string` | Regex constraining authorized Catena-X BPNL codes |
| `agt:claimStatementText` | `agt:EpistemicClaim` | `xsd:string` | Natural-language statement of an assertion |
| `agt:classificationRank` | `agt:SecurityClassification` | `xsd:integer` | Numeric clearance rank (`0`–`4`) |
| `agt:confidenceScore` | `agt:EpistemicClaim` | `xsd:decimal` | Assertion confidence (`0.0`–`1.0`) |
| `agt:contextWindowCleared` | `agt:PromptCompilationEvent` | `xsd:boolean` | Clearance result of prompt compilation |
| `agt:epistemicRank` | `agt:EpistemicTier` | `xsd:integer` | Ordinal trust ranking across evidence tiers |
| `agt:isSideEffecting` | `agt:MCPToolSpecification` | `xsd:boolean` | Whether invoking the tool mutates state |
| `agt:maxTargetVinCount` | `agt:MCPToolSpecification` | `xsd:integer` | Maximum VIN blast radius per call |
| `agt:maxTokenBudget` | `ctx:SemanticContextSlice` | `xsd:integer` | Prompt token ceiling for the slice |
| `agt:mcpToolName` | `agt:MCPToolSpecification` | `xsd:string` | `namespace.action` tool identifier |
| `agt:policyEffectiveDate` | `agt:ContextWindowPolicy` | `xsd:dateTime` | Effective start date of ODRL policy |
| `agt:rdf12TripleTermRef` | `agt:EpistemicClaim` | `xsd:string` | Stringified `<<( s p o )>>` triple-term reference |
| `agt:requiresHumanSignOff` | `agt:MCPToolSpecification` | `xsd:boolean` | Requires `HumanSupervisorRole` approval |
| `agt:requiresQuorumCount` | `agt:MCPToolSpecification` | `xsd:integer` | Minimum distinct approvers required |
| `agt:toolJsonSchemaUri` | `agt:MCPToolSpecification` | `xsd:anyURI` | JSON Schema URI for tool arguments |

#### Named Individuals (29)

| Class | Individuals |
| :--- | :--- |
| `agt:ActionGovernanceDecision` (4) | `agt:Autonomous_Allow`, `agt:DualAgent_Consensus`, `agt:Escalate_HITL`, `agt:Hard_Block` |
| `agt:ArgumentationStatus` (4) | `agt:Contested`, `agt:Defeated`, `agt:Undecided`, `agt:Warranted` |
| `agt:AutonomyTier` (4) | `agt:Tier0_AdvisoryOnly`, `agt:Tier1_HumanOnTheLoop`, `agt:Tier2_DualAgentConsensus`, `agt:Tier3_BoundedAutonomous` |
| `agt:BlastRadiusLevel` (4) | `agt:Low_ReadOnly`, `agt:Medium_SingleAsset`, `agt:High_FleetOrLine`, `agt:Critical_SafetyOrRegulatory` |
| `agt:EpistemicTier` (5) | `agt:Tier_LLMHypothesized`, `agt:Tier_SelfDeclared`, `agt:Tier_SensorFused`, `agt:Tier_HILVerified`, `agt:Tier_ThirdPartyAudited` |
| `agt:ReversibilityClass` (3) | `agt:StrictlyReversible`, `agt:CompensatableRollback`, `agt:Irreversible` |
| `agt:SecurityClassification` (5) | `agt:Public`, `agt:OEM_Internal`, `agt:CatenaX_BPN_Restricted`, `agt:Tier3_TradeSecret`, `agt:ExportControlled` |

---

### Module 4 — Multilingual SKOS Grounding (`04-skos-multilingual-grounding.ttl`)

| Kind | Count | Exact Terms |
| :--- | ---: | :--- |
| **Classes** | 4 | `skg:ExternalStandardScheme` (`skos:ConceptScheme`), `skos:ConceptScheme`, `skos:Concept`, `skos:Collection` (`bfo:BFO_0000031`) |
| **Object Properties** | 17 | `skg:groundsControlledValue`, `skos:broadMatch`, `skos:broader`, `skos:broaderTransitive`, `skos:closeMatch`, `skos:exactMatch`, `skos:hasTopConcept`, `skos:inScheme`, `skos:mappingRelation`, `skos:member`, `skos:narrowMatch`, `skos:narrower`, `skos:narrowerTransitive`, `skos:related`, `skos:relatedMatch`, `skos:semanticRelation`, `skos:topConceptOf` |
| **Datatype Properties** | 2 | `skg:requiredLangTags` (`en,de,sr,fr,it,cs`), `skos:notation` (`xsd:string`) |
| **Annotation Properties** | 8 | `skg:groundsOntologyClass`, `skg:sourceStandardRef`, `skos:altLabel`, `skos:changeNote`, `skos:definition`, `skos:hiddenLabel`, `skos:prefLabel`, `skos:scopeNote` |
| **Schemes & Collection** | 5 | `skg:AutoPhysicalAIScheme`, `skg:CatenaX_BatteryPassScheme`, `skg:ISO26262Scheme`, `skg:UNR155_R156Scheme`, `skg:Collection_AgenticGovernanceCritical` |
| **Canonical Concepts** | 8 | `skg:Concept_Vehicle`, `skg:Concept_SafetyAndCompliance`, `skg:Concept_BatteryPassport`, `skg:Concept_ExportControlledData`, `skg:Concept_ASIL_D`, `skg:Concept_HomologationHold`, `skg:Concept_OTA_UpdateBlock`, `skg:Concept_ThirdPartyAuditedEvidence` |
| **External Crosswalk Concepts** | 5 | `skg:Ext_CatenaX_BatteryPass_AAS`, `skg:Ext_ISO26262_ASIL_D`, `skg:Ext_ISO26262_SafetyIntegrity`, `skg:Ext_UNR155_CSMS_Audit`, `skg:Ext_UNR156_RXSWIN_Update` |

---

### Module 5 — Governed Schema Evolution (`05-evolution-v1-to-v2-bridge.ttl`)

| Kind | Count | Exact Terms |
| :--- | ---: | :--- |
| **Classes (`evo:*`)** | 7 | `evo:BackwardCompatibilityStatus`, `evo:MigrationRule`, `evo:ExactRenameRule`, `evo:ClassSplitRule`, `evo:ClassMergeRule`, `evo:DeprecationNotice`, `evo:OntologyReleaseVersion` |
| **Deprecated Class Stubs (`auto:*`)** | 2 | `auto:CoarseSafetyLevel` (`owl:deprecated true` -> `auto:ASILLevel`), `auto:LegacyBatteryCertBundle` (`owl:deprecated true` -> `auto:BatteryPassport`) |
| **Object Properties** | 8 | `evo:governedByMigrationRule`, `evo:hasCompatibilityStatus`, `evo:precedesVersion`, `evo:relatesToSKOSConcept`, `evo:resolvesDeprecation`, `evo:sourceVersion`, `evo:supersedesVersion`, `evo:targetVersion` |
| **Datatype Properties** | 5 | `evo:changeTicketID` (`CHG-AUTO-YYYY-NNN`), `evo:isBreakingChange`, `evo:releaseDate`, `evo:sunsetDate`, `evo:versionTag` (`MAJOR.MINOR.PATCH`) |
| **Annotation Properties** | 4 | `evo:deprecatedSourceIRI`, `evo:migrationRationale`, `evo:replacedByIRI`, `evo:sparqlTransformHint` |
| **Release & Status Individuals** | 6 | `evo:Release_v1_0_0`, `evo:Release_v1_1_0`, `evo:Release_v2_0_0`, `evo:BreakingRequiresMigration`, `evo:DeprecatedWithBridge`, `evo:FullyBackwardCompatible` |
| **Deprecation & Rule Individuals** | 6 | `evo:DepNotice_CoarseSafetyLevel_v1`, `evo:DepNotice_FragmentedBatteryCert_v1_1`, `evo:DepNotice_LegacyOTABlock_v1`, `evo:Rule_Merge_BatteryAuditEvidence_v1_to_v2`, `evo:Rule_Rename_OTA_Block_v1_to_v2`, `evo:Rule_Split_SafetyLevel_v1_to_v2` |
| **v2 Replacement Stub (`auto:*`)** | 1 | `auto:UNR156_RXSWIN_UpdateBlock` (replaces deprecated `auto:BlockOTA_ReHomologationRequired`) |

---

### Relational Layer (`mappings/automotive-enterprise.sql`, 14 Tables) & OBDA (25 Mappings)

| Table | Primary Key | Rows (`seed_enterprise_db.py`, 520 VINs) | OBDA Mapping ID(s) |
| :--- | :--- | ---: | :--- |
| `oem_orgs` | `bpn_code` | 1 | `map-oems` |
| `plants` | `plant_code` | 4 (`MUC`, `DGF`, `ING`, `BER`) | `map-plants` |
| `production_lines` | `line_code` | 4 (`11,200`–`16,000 EUR/min`) | `map-lines`, `map-plant-lines` |
| `suppliers` | `bpn_code` | 6 (Tiers 1–3) | `map-suppliers` |
| `matmas_materials` | `part_number` | 5 | *(joined via `bommat_equi_installs`)* |
| `vda4987_batches` | `batch_code` | 8 | `map-batches`, `map-batch-upstream` |
| `defect_alerts` | `alert_id` | 1 (`ALERT-SIC-2026-01`, `1,850 EUR/VIN`) | `map-defects`, `map-batch-defects` |
| `software_packages` | `sw_id` | 2 (`4.1.0`, `4.2.1`) | `map-software`, `map-rxswin` |
| `cve_advisories` | `cve_id` | 1 (`CVE-2026-48102`, CVSS `8.6`) | `map-cves`, `map-batch-cves`, `map-sw-cves` |
| `vehicles` | `vin` | 520 | `map-vehicles` |
| `bommat_equi_installs` | `install_id` | 1,560 (3 parts/VIN, bitemporal) | `map-installs-inverter`, `map-installs-pack`, `map-installs-cell`, `map-install-situation`, `map-install-vt`, `map-vehicle-parts` |
| `battery_passports` | `passport_id` | 520 (`26` `HoldHomologation`) | `map-battery-passports`, `map-pack-passport` |
| `fleet_incidents` | `incident_id` | ~26 (every 20th VIN in defective lineage) | `map-incidents` |
| `ota_deployments` | `ota_id` | 52 (`BlockOTA_ReHomologationRequired`) | `map-ota` |

### SHACL / SHACL-AF Guardrail Modules (6 Files)

| File | Enforced Shapes & Rules | Severity |
| :--- | :--- | :--- |
| `shacl/01-agent-mcp-action-guardrails.ttl` | `MCPToolSpecificationShape`, `MCPToolInvocationShape` (distinct approvers up to quorum 3), `A2AHandoffEventShape`, `MCPToolCompensationWarningShape` | `Violation` + `Warning` |
| `shacl/02-physical-ai-sotif-openodd.ttl` | `PhysicalAIIncidentSituationShape`, `QUDTQuantityValueShape`, `ValidTimeIntervalShape`, `EpistemicTimeIntervalShape`, `EpistemicClaimShape` | `Violation` |
| `shacl/03-battery-passport-unr156-gates.ttl` | `BatteryPassportShape` (2027 disclosure), `BatteryPassport2031ReadinessWarningShape` (Co/Li/Ni 16/6/6%, PCF 75), `OTAUpdateDeploymentShape` (UN R156, ASIL-D evidence, CVSS >= 7.0) | `Violation` + `Warning` |
| `shacl/04-odrl22-context-sovereignty.ttl` | `SemanticContextSliceShape` (`sha256`), `ContextWindowPolicyShape`, `PromptCompilationEventShape` (ODRL prohibition + role clearance) | `Violation` |
| `shacl/05-agentic-decision-rules-af.ttl` | `BatchLineageRuleShape`, `ComplianceInferenceRuleShape`, `BatteryPassportHoldRuleShape`, `MCPDecisionTierRuleShape`, `TaintPropagationRuleShape` | SHACL-AF `sh:SPARQLRule` |
| `shacl/skos-and-evolution-shapes.ttl` | `ConceptSchemeShape`, `ConceptShape` (6-lang coverage, S13, S14, S27), `ConceptIntraSchemeMappingWarningShape`, `CollectionShape`, `OntologyReleaseVersionShape`, `MigrationRuleShape`, `DeprecationNoticeShape` | `Violation` + `Warning` |

---

## Competency Questions & Query Suite

| ID | Query File | Scope | Verified Output |
| :--- | :--- | :--- | :--- |
| **CQ1** | `sparql/cq1-closed-loop-blast-radius-eur.rq` | Incident -> Tier-3 SiC batch -> affected VINs, plant downtime (`EUR/min`), recall cost (`EUR/VIN`), CVE | 2 rows (`VIN_001` Munich `14,500.00 EUR/min`; `VIN_002` Dingolfing `11,200.00 EUR/min`; `1,850.00 EUR/VIN`; `CVE-2026-48102`) |
| **CQ2** | `sparql/cq2-rdf12-epistemic-conflict-audit.rq` | Reified conflict pairs, epistemic tiers, argumentation status, taint source | 2 pairs (`SensorFused 0.96` vs. `LLMHypothesized 0.91`; `ThirdPartyAudited 0.98` vs. `SelfDeclared 0.72` tainted) |
| **CQ2\*** | `sparql/cq2-rdf12-sparqlstar.rq` | Native RDF-star `<< ?s ?p ?o >>` query in GraphDB 11.5.3 | 4 rows in `0.1s` |
| **CQ3** | `sparql/cq3-odrl22-context-window-filter.rq` | ODRL 2.2 `ALLOW` vs. `REDACT` per slice and Catena-X AAS submodel | 4 rows (`SM_CellChemistry_Secret` -> `REDACT`; `SM_BatteryPassport_Public`, `SM_PCF_Shared` -> `ALLOW`) |
| **CQ4** | `sparql/cq4-multiagent-a2a-mcp-routing.rq` | MCP invocations, tool flags, distinct approver counts, governance decisions | 4 rows (`Autonomous_Allow`, `DualAgent_Consensus`, `Escalate_HITL`, `Hard_Block`) |
| **CQ5** | `sparql/cq5-eu-battery-passport-2027-gate.rq` | Disclosure completeness, evidence presence, 2031 readiness flag | 3 rows (`VIN001`/`VIN002` `AllowRelease`/`PASS`; `VIN003` `HoldHomologation`/`REVIEW`) |
| **CQ6** | `sparql/cq6-unr156-ota-bitemporal-bom.rq` | UN R156 RXSWIN / ASIL-D / CVSS across all 4 bitemporal BOM stages | 4 rows (`AsDesignedBOM`, `AsBuiltBOM`, `AsMaintainedBOM`, `AsOperatedBOM`) + `UNR156_RXSWIN_UpdateBlock` |
| **CQ7** | `sparql/cq7-multilingual-skos-grounding.rq` | Cross-lingual and typo lookup across `de`, `en`, `fr`, `it`, `cs`, `sr` | 6 hits (`Bateriový pas`, `Blocco omologazione`, `Hochvoltspeicher`, `Pack batterie`, `Rückruf`, `asil4`) |
| **CQ8** | `sparql/cq8-ontoclean-evolution-governance.rq` | OntoClean rigidity check (`+R` under `~R`) and `owl:deprecated` replacement check | 3 rows (0 rigidity violations; all 3 deprecated terms `OK`) |

Additional utility queries in `sparql/`: `01-multilingual-rag-lookup.rq`, `02-skos-governance-critical-audit.rq`, `03-v1-to-v2-migration-report.rq`.

---

## Deterministic Context Compiler (`src/context_compiler.py`)

Compiles a canonical JSON-LD payload for an agent and context slice while returning an `audit` envelope containing:

- `context_hash` (`sha256:...` over canonical sorted JSON-LD bytes)
- `max_token_budget`, `estimated_tokens`, and `within_budget`
- `allowed_count` and `redacted_entities` (reasons: `odrl_prohibition`, `clearance_exceeded`, `bpn_pattern_mismatch`)
- `suppressed_claims` (reasons: `argumentation_status:Defeated` / `Contested` / `Undecided`, `tainted_source`) and `tainted_sources`
- `obligations` (`odrl:Duty` IRIs bound to the active policy)

```bash
python src/context_compiler.py \
  --agent [http://neurozeljko.org/ontologies/automotive-ai/data#Agent_Homologation](http://neurozeljko.org/ontologies/automotive-ai/data#Agent_Homologation) \
  --slice [http://neurozeljko.org/ontologies/automotive-ai/data#Slice_BatteryAudit_LeakCheck](http://neurozeljko.org/ontologies/automotive-ai/data#Slice_BatteryAudit_LeakCheck) \
  --policy [http://neurozeljko.org/ontologies/automotive-ai/data#Policy_CatenaX_ContextWindow_v1](http://neurozeljko.org/ontologies/automotive-ai/data#Policy_CatenaX_ContextWindow_v1) \
  --bpn BPNL00000000OEM1 \
  --strict
```

---

## Repository Structure

```text
.
├── ontology/
│   ├── 01-upper-bfo-iof-context.ttl
│   ├── 02-automotive-physical-ai-domain.ttl
│   ├── 03-agentic-llm-mcp-control.ttl
│   ├── 04-skos-multilingual-grounding.ttl
│   ├── 05-evolution-v1-to-v2-bridge.ttl
│   └── catalog-v001.xml
├── data/
│   ├── golden-closed-loop-abox.ttl
│   └── epistemic-evidence-rdf12.ttl
├── mappings/
│   ├── automotive-enterprise.sql
│   ├── seed_enterprise_db.py
│   └── automotive-vkg.obda
├── shacl/
│   ├── 01-agent-mcp-action-guardrails.ttl
│   ├── 02-physical-ai-sotif-openodd.ttl
│   ├── 03-battery-passport-unr156-gates.ttl
│   ├── 04-odrl22-context-sovereignty.ttl
│   ├── 05-agentic-decision-rules-af.ttl
│   └── skos-and-evolution-shapes.ttl
├── sparql/
│   ├── cq1-closed-loop-blast-radius-eur.rq
│   ├── cq2-rdf12-epistemic-conflict-audit.rq
│   ├── cq2-rdf12-sparqlstar.rq
│   ├── cq3-odrl22-context-window-filter.rq
│   ├── cq4-multiagent-a2a-mcp-routing.rq
│   ├── cq5-eu-battery-passport-2027-gate.rq
│   ├── cq6-unr156-ota-bitemporal-bom.rq
│   ├── cq7-multilingual-skos-grounding.rq
│   ├── cq8-ontoclean-evolution-governance.rq
│   ├── 01-multilingual-rag-lookup.rq
│   ├── 02-skos-governance-critical-audit.rq
│   └── 03-v1-to-v2-migration-report.rq
├── src/
│   └── context_compiler.py
├── scripts/
│   └── export_artifacts.py
├── tests/
│   ├── test_ontology_suite.py
│   ├── shacl-validation-report.ttl
│   └── cq1-cq8-results.csv
├── docs/
│   └── competency-questions.md
├── .github/workflows/
│   └── ci.yml
├── graphdb-closed-loop.png
├── graphdb-agentic-governance.png
├── graphdb-rdf12-query.png
└── requirements.txt
```

---

## Quick Start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 1. Generate deterministic 520-VIN SQLite database
python mappings/seed_enterprise_db.py

# 2. Run full verification suite (23 checks)
pytest -v

# 3. Export SHACL-AF report and CQ1-CQ8 CSV via pyshacl / rdflib
python scripts/export_artifacts.py

# 4. Run ODRL-filtered JSON-LD context compiler
python src/context_compiler.py \
  --slice [http://neurozeljko.org/ontologies/automotive-ai/data#Slice_BatteryAudit_LeakCheck](http://neurozeljko.org/ontologies/automotive-ai/data#Slice_BatteryAudit_LeakCheck) \
  --bpn BPNL00000000OEM1 \
  --strict
```

### Loading into GraphDB 11.5.3

1. Create repository `automotive-physical-ai` (`OWL2-RL` or `OWL-Horst` ruleset).
2. Import `ontology/01..05-*.ttl` and `data/golden-closed-loop-abox.ttl` into the default graph.
3. Import `data/epistemic-evidence-rdf12.ttl` into a named graph (for example `http://neurozeljko.org/ontologies/automotive-ai/graph/rdf12`; select `Turtle*` format if prompted).
4. Execute `sparql/cq2-rdf12-sparqlstar.rq` in the **SPARQL** tab for native triple-term evidence retrieval.

---

## Verification Status & Known Boundaries

- **Automated tests (`pytest -v`):** `23 passed, 1 warning` (Python `3.10.4`, `pytest 9.2.0`; the single warning is `rdflib`'s benign `XSD._mock_name` inspection notice). Includes positive SHACL-AF materialization, 15 negative mutation gates, CQ1–CQ8, OntoClean rigidity violation test, deterministic context compiler and BPNL denial tests, 520-VIN recursive SQL blast radius (`52` affected VINs, `96,200.00 EUR` recall estimate), structural OBDA validation, and RDF-star file presence.
- **SHACL-AF report (`tests/shacl-validation-report.ttl`):** `0` `sh:Violation` results and `3` expected `sh:Warning` advisories (`Tool_HaltLine` and `Tool_ReleaseBatch` lack compensating tools; `BatteryPassport_VIN003` falls below 2031 recycled-content targets / 75 kg CO2e/kWh OEM PCF ceiling). Advisory checks sit on dedicated `sh:NodeShape` blocks so `pyshacl` preserves `sh:Warning` severity.
- **EU 2023/1542 regulatory phasing:** Mandatory disclosure fields and verification evidence are enforced as `sh:Violation` gates (aligned with February 18, 2027), while 2031 recycled-content minimums (Co 16%, Li 6%, Ni 6%) are modeled as `sh:Warning` advisories.
- **Artifact origin & live VKG scope:** `tests/shacl-validation-report.ttl` and `tests/cq1-cq8-results.csv` are generated locally by `scripts/export_artifacts.py` (`pyshacl` and `rdflib`). `mappings/automotive-vkg.obda` is validated structurally against SQL DDL and ontology IRIs inside `pytest`; when connecting SQLite to a live Ontop 5.5.0 virtual repository in GraphDB, cast the integer `changes_type_approval` column to boolean literals if required by the JDBC driver.
- **OntoClean coverage:** `cq8` enforces the core rigidity check (`+R` must not subclass `~R`); identity, unity, and dependence meta-rules remain extensible.
- **Non-punning OWL discipline:** Cross-layer links from SKOS concepts and evolution rules to OWL classes use IRI-valued annotation properties (`skg:groundsOntologyClass`, `evo:deprecatedSourceIRI`, `evo:replacedByIRI`).
- **CI workflow:** `.github/workflows/ci.yml` runs `pytest -v`, artifact export, and a context-compiler smoke test on pushes and pull requests to `main`.

## Author

**Željko Popov** — [@neurozeljko](https://github.com/neurozeljko)

## License

Specify repository license (for example MIT or Apache-2.0) before external reuse.
