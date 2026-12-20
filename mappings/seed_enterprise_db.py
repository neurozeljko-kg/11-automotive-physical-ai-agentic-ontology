from __future__ import annotations

import argparse
import random
import sqlite3
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCHEMA_PATH = ROOT / "automotive-enterprise.sql"
DEFAULT_DB = ROOT / "automotive_enterprise.db"


def seed_database(db_path: Path, vin_count: int = 520, seed: int = 42) -> None:
    rng = random.Random(seed)
    if db_path.exists():
        db_path.unlink()

    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("PRAGMA foreign_keys = ON;")
    cur.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))

    cur.execute("INSERT INTO oem_orgs VALUES ('BPNL00000000OEM1', 'BavariaEV AG', 'DE')")

    plants = [
        ("MUC", "Munich Main Plant", "Munich", "DE", "BPNL00000000OEM1"),
        ("DGF", "Dingolfing E-Drive Plant", "Dingolfing", "DE", "BPNL00000000OEM1"),
        ("ING", "Ingolstadt Assembly Plant", "Ingolstadt", "DE", "BPNL00000000OEM1"),
        ("BER", "Berlin-Brandenburg Battery & Vehicle Plant", "Gruenheide", "DE", "BPNL00000000OEM1"),
    ]
    cur.executemany("INSERT INTO plants VALUES (?, ?, ?, ?, ?)", plants)

    lines = [
        ("LINE-MUC-GA1", "MUC", "MUC General Assembly 1", 14500.00),
        ("LINE-DGF-ED2", "DGF", "DGF E-Drive Integration 2", 11200.00),
        ("LINE-ING-GA3", "ING", "ING Final Assembly 3", 12800.00),
        ("LINE-BER-BAT1", "BER", "BER High-Voltage Pack Line 1", 16000.00),
    ]
    cur.executemany("INSERT INTO production_lines VALUES (?, ?, ?, ?)", lines)

    suppliers = [
        ("BPNL00000000T1AA", "AlpinePower Electronics GmbH", 1, "DE"),
        ("BPNL00000000T1BB", "SwabianDrive Inverters AG", 1, "DE"),
        ("BPNL00000000T2AA", "DanubeCell Modules GmbH", 2, "AT"),
        ("BPNL00000000T2BB", "BohemiaPack Assemblies s.r.o.", 2, "CZ"),
        ("BPNL00000000T3AA", "NordSemiconductor SiC AG", 3, "DE"),
        ("BPNL00000000T3BB", "RheinCathode Materials GmbH", 3, "DE"),
    ]
    cur.executemany("INSERT INTO suppliers VALUES (?, ?, ?, ?)", suppliers)

    materials = [
        ("HV-PACK-95KWH-V2", "95 kWh Traction Battery Pack", "TractionBatteryPack", "ASIL_C", 0),
        ("INV-SIC-800V-R2", "800V SiC Traction Inverter", "PowerInverter", "ASIL_D", 1),
        ("SIC-MOSFET-1200V-G3", "1200V SiC MOSFET Die", "SemiconductorComponent", "ASIL_D", 0),
        ("CELL-MOD-NMC811-A", "NMC811 Battery Cell Module", "BatteryCellModule", "ASIL_C", 0),
        ("ECU-VLA-ORIN-X2", "Autonomous VLA Compute ECU", "ElectronicControlUnit", "ASIL_D", 1),
    ]
    cur.executemany("INSERT INTO matmas_materials VALUES (?, ?, ?, ?, ?)", materials)

    batches = [
        ("BATCH-T3-SIC-2026Q4", "SIC-MOSFET-1200V-G3", "BPNL00000000T3AA", None, "2026-10-08T06:00:00Z", "VDA4987-2026-1008-A"),
        ("BATCH-T3-SIC-2026Q3", "SIC-MOSFET-1200V-G3", "BPNL00000000T3AA", None, "2026-08-14T06:00:00Z", "VDA4987-2026-0814-B"),
        ("BATCH-T3-CAM-2026Q4", "CELL-MOD-NMC811-A", "BPNL00000000T3BB", None, "2026-10-12T06:00:00Z", "VDA4987-2026-1012-C"),
        ("BATCH-T1-INV-2026W49", "INV-SIC-800V-R2", "BPNL00000000T1AA", "BATCH-T3-SIC-2026Q4", "2026-12-01T08:00:00Z", "VDA4987-2026-1201-D"),
        ("BATCH-T1-INV-2026W44", "INV-SIC-800V-R2", "BPNL00000000T1BB", "BATCH-T3-SIC-2026Q3", "2026-10-28T08:00:00Z", "VDA4987-2026-1028-E"),
        ("BATCH-T2-CELL-2026Q4", "CELL-MOD-NMC811-A", "BPNL00000000T2AA", "BATCH-T3-CAM-2026Q4", "2026-11-10T08:00:00Z", "VDA4987-2026-1110-F"),
        ("BATCH-T2-CELL-2026Q3", "CELL-MOD-NMC811-A", "BPNL00000000T2BB", "BATCH-T3-CAM-2026Q4", "2026-09-18T08:00:00Z", "VDA4987-2026-0918-G"),
        ("BATCH-T1-PACK-2026W49", "HV-PACK-95KWH-V2", "BPNL00000000T2AA", "BATCH-T2-CELL-2026Q4", "2026-12-02T09:00:00Z", "VDA4987-2026-1202-H"),
    ]
    cur.executemany("INSERT INTO vda4987_batches VALUES (?, ?, ?, ?, ?, ?)", batches)

    cur.execute(
        "INSERT INTO defect_alerts VALUES (?, ?, ?, ?, ?, ?)",
        (
            "ALERT-SIC-2026-01",
            "BATCH-T3-SIC-2026Q4",
            "CRITICAL",
            "SiC gate-oxide thermal cracking under sustained high-load braking",
            1850.00,
            "2026-12-18T07:05:00Z",
        ),
    )

    sw_rows = [
        ("SW-INV-4-1-0", "4.1.0", "R156-BEV-INV-0041", "ASIL_D", "2026-09-10T00:00:00Z"),
        ("SW-INV-4-2-1", "4.2.1", "R156-BEV-INV-0042", "ASIL_D", "2026-12-14T00:00:00Z"),
    ]
    cur.executemany("INSERT INTO software_packages VALUES (?, ?, ?, ?, ?)", sw_rows)

    cur.execute(
        "INSERT INTO cve_advisories VALUES (?, ?, ?, ?, ?)",
        (
            "CVE-2026-48102",
            8.6,
            "BATCH-T3-SIC-2026Q4",
            "SW-INV-4-2-1",
            "CAN-FD diagnostic buffer overflow allowing unauthorized torque derating bypass",
        ),
    )

    base_dt = datetime(2026, 9, 1, 8, 0, tzinfo=timezone.utc)
    plant_line_pairs = [
        ("MUC", "LINE-MUC-GA1"),
        ("DGF", "LINE-DGF-ED2"),
        ("ING", "LINE-ING-GA3"),
        ("BER", "LINE-BER-BAT1"),
    ]

    affected_count = 0
    noncompliant_passports = 0

    for idx in range(1, vin_count + 1):
        vin = f"WBA11EV2026{idx:06d}"
        plant_code, line_code = plant_line_pairs[(idx - 1) % len(plant_line_pairs)]
        mode = "ShadowMode" if idx % 6 == 0 else "ProductionFleet"
        assembled = (base_dt + timedelta(hours=idx * 4)).strftime("%Y-%m-%dT%H:%M:%SZ")
        model = "BEV-95-AWD" if idx % 2 == 0 else "BEV-95-RWD"
        bom_rev = f"EQUI-{plant_code}-2026-R{(idx % 3) + 1}"

        cur.execute(
            "INSERT INTO vehicles VALUES (?, ?, ?, ?, ?, ?, ?)",
            (vin, model, plant_code, line_code, mode, assembled, bom_rev),
        )

        # Route ~10% of fleet through defective Tier-3 SiC lineage
        defective_inv = idx % 10 == 0
        if defective_inv:
            affected_count += 1
        inv_batch = "BATCH-T1-INV-2026W49" if defective_inv else "BATCH-T1-INV-2026W44"
        cell_batch = "BATCH-T2-CELL-2026Q4" if idx % 2 == 0 else "BATCH-T2-CELL-2026Q3"

        inv_serial = f"INV-SER-{idx:05d}"
        pack_serial = f"BAT-SER-{idx:05d}"
        cell_serial = f"CMOD-SER-{idx:05d}"
        sw_id = "SW-INV-4-2-1" if idx % 12 == 0 else "SW-INV-4-1-0"

        installs = [
            (f"INS-PACK-{idx:05d}", vin, pack_serial, "HV-PACK-95KWH-V2", "BATCH-T1-PACK-2026W49", None, None, assembled, None, assembled, None),
            (f"INS-CELL-{idx:05d}", vin, cell_serial, "CELL-MOD-NMC811-A", cell_batch, pack_serial, None, assembled, None, assembled, None),
            (f"INS-INV-{idx:05d}", vin, inv_serial, "INV-SIC-800V-R2", inv_batch, None, sw_id, assembled, None, assembled, None),
        ]
        cur.executemany("INSERT INTO bommat_equi_installs VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", installs)

        # Battery passport compliance split (~5% non-compliant / self-declared)
        noncompliant = idx % 20 == 0
        if noncompliant:
            noncompliant_passports += 1
            pcf = round(rng.uniform(74.0, 86.0), 2)
            co_pct = round(rng.uniform(9.0, 13.5), 2)
            li_pct = round(rng.uniform(1.5, 4.0), 2)
            ni_pct = round(rng.uniform(2.0, 4.5), 2)
            ev_tier = "Tier_SelfDeclared"
            decision = "HoldHomologation"
        else:
            pcf = round(rng.uniform(52.0, 64.5), 2)
            co_pct = round(rng.uniform(16.2, 22.0), 2)
            li_pct = round(rng.uniform(6.2, 10.5), 2)
            ni_pct = round(rng.uniform(6.3, 12.0), 2)
            ev_tier = "Tier_ThirdPartyAudited"
            decision = "AllowRelease"

        soh = round(rng.uniform(95.5, 99.8), 2)
        cur.execute(
            "INSERT INTO battery_passports VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                f"urn:cx:bp:DE:BAVEV:2026:{idx:06d}",
                vin,
                pack_serial,
                pcf,
                co_pct,
                li_pct,
                ni_pct,
                soh,
                ev_tier,
                decision,
                assembled,
            ),
        )

        if defective_inv and idx % 20 == 0:
            cur.execute(
                "INSERT INTO fleet_incidents VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    f"INC-2026-{idx:05d}",
                    vin,
                    mode,
                    "Vehicle.Powertrain.TractionBattery.Temperature.Max",
                    "WinterAutobahn_BlackIce",
                    round(rng.uniform(86.0, 97.5), 2),
                    round(rng.uniform(95.0, 132.0), 2),
                    "ALERT-SIC-2026-01",
                    "2026-12-18T06:42:10Z",
                    "2026-12-18T06:42:11Z",
                ),
            )

        if defective_inv:
            cur.execute(
                "INSERT INTO ota_deployments VALUES (?, ?, ?, ?, ?, ?)",
                (
                    f"OTA-INV-{idx:05d}",
                    vin,
                    "SW-INV-4-2-1",
                    1,
                    "BlockOTA_ReHomologationRequired",
                    "2026-12-19T12:00:00Z",
                ),
            )

    conn.commit()
    conn.close()
    print(
        f"Seeded {db_path}: {vin_count} VINs | "
        f"{affected_count} affected by defective Tier-3 SiC lineage | "
        f"{noncompliant_passports} HoldHomologation battery passports"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Seed deterministic automotive enterprise SQLite database.")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB)
    parser.add_argument("--vins", type=int, default=520)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    seed_database(args.db, args.vins, args.seed)


if __name__ == "__main__":
    main()
