CREATE TABLE oem_orgs (
    bpn_code    VARCHAR(32) PRIMARY KEY,
    org_name    VARCHAR(128) NOT NULL,
    country     CHAR(2) NOT NULL
);

CREATE TABLE plants (
    plant_code  VARCHAR(16) PRIMARY KEY,
    plant_name  VARCHAR(128) NOT NULL,
    city        VARCHAR(64) NOT NULL,
    country     CHAR(2) NOT NULL,
    oem_bpn     VARCHAR(32) NOT NULL REFERENCES oem_orgs(bpn_code)
);

CREATE TABLE production_lines (
    line_code            VARCHAR(24) PRIMARY KEY,
    plant_code           VARCHAR(16) NOT NULL REFERENCES plants(plant_code),
    line_name            VARCHAR(128) NOT NULL,
    downtime_eur_per_min DECIMAL(12,2) NOT NULL
);

CREATE TABLE suppliers (
    bpn_code      VARCHAR(32) PRIMARY KEY,
    supplier_name VARCHAR(128) NOT NULL,
    tier_level    INTEGER NOT NULL,
    country       CHAR(2) NOT NULL
);

-- SAP S/4HANA MATMAS mirror
CREATE TABLE matmas_materials (
    part_number        VARCHAR(40) PRIMARY KEY,
    material_desc      VARCHAR(160) NOT NULL,
    component_type     VARCHAR(40) NOT NULL,
    asil_level         VARCHAR(16) NOT NULL,
    is_rxswin_relevant INTEGER NOT NULL
);

-- VDA 4987 ASN / multi-tier batch traceability
CREATE TABLE vda4987_batches (
    batch_code          VARCHAR(48) PRIMARY KEY,
    part_number         VARCHAR(40) NOT NULL REFERENCES matmas_materials(part_number),
    supplier_bpn        VARCHAR(32) NOT NULL REFERENCES suppliers(bpn_code),
    upstream_batch_code VARCHAR(48) REFERENCES vda4987_batches(batch_code),
    manufactured_at     VARCHAR(32) NOT NULL,
    shipping_asn_ref    VARCHAR(48) NOT NULL
);

CREATE TABLE defect_alerts (
    alert_id           VARCHAR(40) PRIMARY KEY,
    batch_code         VARCHAR(48) NOT NULL REFERENCES vda4987_batches(batch_code),
    severity           VARCHAR(24) NOT NULL,
    summary            VARCHAR(255) NOT NULL,
    recall_eur_per_vin DECIMAL(12,2) NOT NULL,
    raised_at          VARCHAR(32) NOT NULL
);

CREATE TABLE software_packages (
    sw_id       VARCHAR(32) PRIMARY KEY,
    sw_version  VARCHAR(32) NOT NULL,
    rxswin_code VARCHAR(48) NOT NULL,
    asil_level  VARCHAR(16) NOT NULL,
    released_at VARCHAR(32) NOT NULL
);

CREATE TABLE cve_advisories (
    cve_id              VARCHAR(32) PRIMARY KEY,
    cvss_score          DECIMAL(4,1) NOT NULL,
    affected_batch_code VARCHAR(48) REFERENCES vda4987_batches(batch_code),
    affected_sw_id      VARCHAR(32) REFERENCES software_packages(sw_id),
    summary             VARCHAR(255) NOT NULL
);

CREATE TABLE vehicles (
    vin             VARCHAR(24) PRIMARY KEY,
    model_code      VARCHAR(32) NOT NULL,
    plant_code      VARCHAR(16) NOT NULL REFERENCES plants(plant_code),
    line_code       VARCHAR(24) NOT NULL REFERENCES production_lines(line_code),
    deployment_mode VARCHAR(24) NOT NULL,
    assembled_at    VARCHAR(32) NOT NULL,
    bom_revision    VARCHAR(40) NOT NULL
);

-- SAP BOMMAT / EQUI 4D bitemporal part installations
CREATE TABLE bommat_equi_installs (
    install_id    VARCHAR(40) PRIMARY KEY,
    vin           VARCHAR(24) NOT NULL REFERENCES vehicles(vin),
    equi_serial   VARCHAR(48) NOT NULL,
    part_number   VARCHAR(40) NOT NULL REFERENCES matmas_materials(part_number),
    batch_code    VARCHAR(48) NOT NULL REFERENCES vda4987_batches(batch_code),
    parent_serial VARCHAR(48),
    sw_id         VARCHAR(32) REFERENCES software_packages(sw_id),
    valid_from    VARCHAR(32) NOT NULL,
    valid_to      VARCHAR(32),
    recorded_at   VARCHAR(32) NOT NULL,
    superseded_at VARCHAR(32)
);

CREATE TABLE battery_passports (
    passport_id          VARCHAR(80) PRIMARY KEY,
    vin                  VARCHAR(24) NOT NULL REFERENCES vehicles(vin),
    battery_serial       VARCHAR(48) NOT NULL,
    pcf_kg_co2e_per_kwh  DECIMAL(6,2) NOT NULL,
    recycled_cobalt_pct  DECIMAL(5,2) NOT NULL,
    recycled_lithium_pct DECIMAL(5,2) NOT NULL,
    recycled_nickel_pct  DECIMAL(5,2) NOT NULL,
    soh_pct              DECIMAL(5,2) NOT NULL,
    evidence_tier        VARCHAR(32) NOT NULL,
    compliance_decision  VARCHAR(40) NOT NULL,
    valid_from           VARCHAR(32) NOT NULL
);

CREATE TABLE fleet_incidents (
    incident_id     VARCHAR(40) PRIMARY KEY,
    vin             VARCHAR(24) NOT NULL REFERENCES vehicles(vin),
    deployment_mode VARCHAR(24) NOT NULL,
    vss_signal_path VARCHAR(128) NOT NULL,
    odd_profile     VARCHAR(64) NOT NULL,
    peak_temp_c     DECIMAL(5,2) NOT NULL,
    velocity_kmh    DECIMAL(5,2) NOT NULL,
    alert_id        VARCHAR(40) REFERENCES defect_alerts(alert_id),
    occurred_at     VARCHAR(32) NOT NULL,
    recorded_at     VARCHAR(32) NOT NULL
);

CREATE TABLE ota_deployments (
    ota_id                VARCHAR(40) PRIMARY KEY,
    vin                   VARCHAR(24) NOT NULL REFERENCES vehicles(vin),
    sw_id                 VARCHAR(32) NOT NULL REFERENCES software_packages(sw_id),
    changes_type_approval INTEGER NOT NULL,
    compliance_decision   VARCHAR(40) NOT NULL,
    planned_at            VARCHAR(32) NOT NULL
);
