#!/usr/bin/env python3
"""Standalone pure-stdlib verification suite for Space Dealer Study AS-044 (16 checks).
Requires only Python 3 standard library (zero external packages)."""
from __future__ import annotations

import csv
import hashlib
import json
import math
import re
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parent

FORBIDDEN_PATTERNS = [
    r"\u2014",
    r" -" + "- ",
    r"\b" + "r" + "tx" + r"\b",
    r"\b" + "40" + "70" + r"\b",
    r"\b" + "nvi" + "dia" + r"\b",
    r"\b" + "vr" + "am" + r"\b",
    r"\b" + "cu" + "da" + r"\b",
    r"\b" + "work" + "station" + r"\b",
    r"paid " + "api",
    r"api " + "spend",
    r"\$0\." + "00",
    r"local " + "gpu",
    r"\b16 " + "gb\b",
    r"\b" + "py" + "torch" + r"\b",
    r"torch\." + "bmm",
    r"astro" + "core",
    r"astro" + "guard",
    r"gpu" + "ceratops",
    r"weird" + "zone",
    r"\b" + "sp" + "ark" + r"\b",
    r"day-" + "4",
    r"h:\\proj" + "ects",
    r"c:\\us" + "ers",
    r"app" + "data",
    r"zal" + "ro",
    r"/opt/" + "zkgolf",
]


def check(name: str, ok: bool, detail: str, results: list) -> None:
    results.append((name, bool(ok), detail))
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {name}: {detail}")


def read_csv(rel: str) -> list[dict[str, str]]:
    with (ROOT / rel).open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def fval(s: str | None) -> float:
    if s is None or s.strip() == "":
        return float("nan")
    try:
        return float(s)
    except ValueError:
        return float("nan")


def bval(s: str | None) -> bool:
    return (s or "").strip().lower() == "true"


def png_dims(p: Path) -> tuple[int, int]:
    b = p.read_bytes()
    assert b[:8] == b"\x89PNG\r\n\x1a\n"
    return struct.unpack(">II", b[16:24])


def main() -> int:
    results: list[tuple[str, bool, str]] = []

    # 01. Required publication pack files present
    req = [
        "README.md",
        ".zenodo.json",
        "CITATION.cff",
        "LICENSE",
        "manifest.json",
        "verify_as044.py",
        "tables/gold12_bh_blindspot_survivors.csv",
        "tables/as044_track_a_massgap_audit.csv",
        "tables/as044_track_b_dusty_nss_masses_blindspot.csv",
        "figures/fig1_bh_blindspots_massgap_and_dusty_plane.png",
        "figures/fig2_live_66m_gaia_epoch_photometry_and_mc_masses.png",
        "figures/gold12_bh_blindspot_cutout_sheet.png",
    ]
    missing = [r for r in req if not (ROOT / r).is_file()]
    check("01_required_files", len(missing) == 0, f"{len(req) - len(missing)}/{len(req)} present (missing={missing})", results)

    # 02. Manifest SHA-256 integrity
    mf = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    bad_hash = []
    for entry in mf.get("files", []):
        fp = ROOT / entry["path"]
        if not fp.is_file():
            bad_hash.append(f"{entry['path']}:missing")
            continue
        got = hashlib.sha256(fp.read_bytes()).hexdigest()
        if got != entry["sha256"]:
            bad_hash.append(f"{entry['path']}:mismatch")
    check(
        "02_manifest_sha256",
        len(bad_hash) == 0 and len(mf.get("files", [])) >= 11,
        f"{len(mf.get('files', []))} files verified (bad={bad_hash})",
        results,
    )

    # 03. High-resolution 300-DPI non-empty PNG figures
    fig_ok = True
    fig_info = []
    for rel in (
        "figures/fig1_bh_blindspots_massgap_and_dusty_plane.png",
        "figures/fig2_live_66m_gaia_epoch_photometry_and_mc_masses.png",
        "figures/gold12_bh_blindspot_cutout_sheet.png",
    ):
        p = ROOT / rel
        w, h = png_dims(p)
        sz = p.stat().st_size
        fig_info.append(f"{p.name}={w}x{h} ({sz // 1024}KB)")
        if w < 4000 or h < 2000 or sz < 500_000:
            fig_ok = False
    check("03_figures_highres", fig_ok, "; ".join(fig_info), results)

    # 04. Track A complete 217-row all-sky attrition funnel & zero registry overlaps
    ta = read_csv("tables/as044_track_a_massgap_audit.csv")
    ta_by_id = {int(r["source_id"]): r for r in ta}
    ta_gold = [r for r in ta if r["disposition"] == "GOLD_TIER1_LOWER_MASS_GAP"]
    ta_t2 = [r for r in ta if r["disposition"] == "TIER2_LOW_EFF_OR_SCAN_CAVEAT"]
    ta_bh = [r for r in ta if r["disposition"] == "BLIND_RECOVERY_OFFICIAL_DR4_BH"]
    ta_ep = [r for r in ta if r["disposition"] == "REJECTED_SHORT_P_ECLIPTIC_POLE_ALIAS"]
    ta_lia = [r for r in ta if r["disposition"] == "REJECTED_LUMINOUS_COMPANION_ALLOWED_LIA"]
    ep_hi60 = sum(1 for r in ta_ep if abs(fval(r["ecliptic_lat_deg"])) > 60.0)
    ta_ok = (
        len(ta) == 217 and len(ta_by_id) == 217
        and len(ta_gold) == 5 and len(ta_t2) == 4 and len(ta_bh) == 29
        and len(ta_ep) == 40 and ep_hi60 == 27 and len(ta_lia) == 100
        and all(not bval(r["in_published_registry_180"]) for r in ta)
    )
    check(
        "04_track_a_217_allsky_funnel",
        ta_ok,
        f"N={len(ta)} (Gold={len(ta_gold)}, Tier2={len(ta_t2)}, BH_rec={len(ta_bh)}, ShortP_EP={len(ta_ep)} [{ep_hi60}/40 |beta|>60], LIA={len(ta_lia)})",
        results,
    )

    # 05. Track A Crown Jewel #1 (DR4 3529448096281322368) & 5 Gold twin-MS exclusion invariants
    cj1 = ta_by_id.get(3529448096281322368)
    min_a_dmw1 = min(fval(r["delta_MW1_vs_twin_ms"]) for r in ta_gold)
    max_a_scan = max(fval(r["scanangle_ampl35_over_err"]) for r in ta_gold)
    a_gold_ok = (
        cj1 is not None
        and 2.55 <= fval(cj1["m2_nss_msun"]) <= 2.70
        and fval(cj1["fluxratio_upper"]) == 0.0
        and fval(cj1["delta_MW1_vs_twin_ms"]) >= 3.70
        and fval(cj1["delta_MW1_vs_triple_ms"]) >= 2.65
        and int(cj1["n_nb_15arcsec"]) == 0
        and fval(cj1["gaia_ep_g_std_mmag"]) < 12.0
        and min_a_dmw1 >= 1.65
        and max_a_scan < 3.0
        and all(int(r["n_nb_6arcsec"]) == 0 and fval(r["period_d"]) >= 600.0 for r in ta_gold)
    )
    check(
        "05_track_a_crown_jewel_and_5_gold",
        a_gold_ok,
        f"CJ1 m2={cj1['m2_nss_msun']} dTwin=+{cj1['delta_MW1_vs_twin_ms']} dTriple=+{cj1['delta_MW1_vs_triple_ms']} nb15=0; 5/5 Gold dTwin>=+{min_a_dmw1:.2f}m, scan<={max_a_scan:.2f}" if cj1 else "CJ1 missing",
        results,
    )

    # 06. Track A TRAP_23 close-blend kill & eccentric K-dwarf siblings verified
    trap23 = ta_by_id.get(5504913429290801280)
    k1 = ta_by_id.get(1339962382546739072)
    k2 = ta_by_id.get(880143291210905600)
    a_sib_ok = (
        trap23 is not None and trap23["disposition"] == "REJECTED_CLOSE_OPTICAL_BLEND_TRAP23" and int(trap23["n_nb_3arcsec"]) >= 3
        and k1 is not None and fval(k1["eccentricity"]) > 0.60 and fval(k1["delta_MW1_vs_twin_ms"]) >= 2.05 and int(k1["n_nb_15arcsec"]) == 0
        and k2 is not None and fval(k2["eccentricity"]) > 0.75 and fval(k2["scanangle_ampl35_over_err"]) < 1.0 and int(k2["n_nb_15arcsec"]) == 0
    )
    check(
        "06_track_a_trap23_and_eccentric_siblings",
        a_sib_ok,
        f"550491 rejected ({trap23['n_nb_3arcsec']} nb<3 arcsec); 133996 e={k1['eccentricity']} dTwin=+{k1['delta_MW1_vs_twin_ms']}; 880143 e={k2['eccentricity']} scan={k2['scanangle_ampl35_over_err']}" if (trap23 and k1 and k2) else "missing",
        results,
    )

    # 07. Track B 144-row blind-spot audit & all 6 teff=NULL stars accounted for
    tb = read_csv("tables/as044_track_b_dusty_nss_masses_blindspot.csv")
    tb_by_id = {int(r["source_id"]): r for r in tb}
    tb_null = [r for r in tb if bval(r["teff_gspphot_is_null"]) and r["track_b_subpool"] == "B1_TEFF_NULL_ASSB1"]
    tb_gold = [r for r in tb if r["disposition"] in ("GOLD_TIER1_DUSTY_BLINDSPOT_CANDIDATE", "GOLD_MASSIVE_OB_SPECTROSCOPIC_FOLLOWUP")]
    tb_t2 = [r for r in tb if r["disposition"] == "TIER2_CLEAN_NSS_MASSES_OMITTED_SIBLING"]
    tb_lpv = [r for r in tb if r["disposition"] == "REJECTED_LPV_MIRA_PULSATOR"]
    bhoi046 = tb_by_id.get(2069473267946643200)
    tb_ok = (
        len(tb) == 144 and len(tb_by_id) == 144
        and len(tb_null) == 6 and all(int(r["has_nss_masses"]) == 0 for r in tb_null)
        and len(tb_gold) == 7 and len(tb_t2) == 11 and len(tb_lpv) == 32
        and bhoi046 is not None and bhoi046["disposition"] == "BLIND_RECOVERY_OFFICIAL_DR4_BH"
        and all(not bval(r["in_published_registry_180"]) for r in tb)
    )
    check(
        "07_track_b_144_dusty_blindspot_audit",
        tb_ok,
        f"N={len(tb)} (6/6 teff=NULL omitted incl. Gaia-BHOI-046, Gold={len(tb_gold)}, Tier2={len(tb_t2)}, LPV_rej={len(tb_lpv)})",
        results,
    )

    # 08. Track B Crown Jewel #2 (DR4 5327030555499756288) & teff=NULL sibling DR4 5880321024408547200
    cj2 = tb_by_id.get(5327030555499756288)
    s588 = tb_by_id.get(5880321024408547200)
    b_cj_ok = (
        cj2 is not None and bval(cj2["teff_gspphot_is_null"]) and int(cj2["has_nss_masses"]) == 0
        and 4900.0 <= fval(cj2["teff_ap_rvs_calib_K"]) <= 5050.0
        and fval(cj2["amf_msun"]) >= 2.35 and fval(cj2["f_spec_msun"]) >= 0.94
        and fval(cj2["mc_darkness_sigma"]) < 1.0 and fval(cj2["mc_m2_edgeon_floor_med"]) >= 2.40
        and fval(cj2["gaia_ep_g_std_mmag"]) < 5.0 and not bval(cj2["has_lpv"])
        and s588 is not None and bval(s588["teff_gspphot_is_null"]) and fval(s588["bp_rp"]) > 5.30
        and fval(s588["f_spec_msun"]) >= 1.20 and fval(s588["mc_m2_edgeon_floor_med"]) >= 2.75
        and fval(s588["gaia_ep_g_std_mmag"]) < 15.0
    )
    check(
        "08_track_b_teff_null_crown_jewel2",
        b_cj_ok,
        f"CJ2 532703: ap_rvs={cj2['teff_ap_rvs_calib_K']}K AMF={cj2['amf_msun']} f_spec={cj2['f_spec_msun']} edge={cj2['mc_m2_edgeon_floor_med']} std={cj2['gaia_ep_g_std_mmag']}mmag; 588032 f_spec={s588['f_spec_msun']} edge={s588['mc_m2_edgeon_floor_med']}" if (cj2 and s588) else "missing",
        results,
    )

    # 09. Track B clean mid-plane omitted giants, eccentric 509754, & HD 240016 follow-up
    s525 = tb_by_id.get(5255418126267148800)
    s509 = tb_by_id.get(509754176428537472)
    hd24 = tb_by_id.get(2008383302396655488)
    b_oth_ok = (
        s525 is not None and fval(s525["scanangle_ampl35_over_err"]) < 3.0 and fval(s525["f_spec_msun"]) > 1.0 and fval(s525["gaia_ep_g_std_mmag"]) < 6.0
        and s509 is not None and fval(s509["eccentricity"]) > 0.68 and fval(s509["scanangle_ampl35_over_err"]) < 2.0 and fval(s509["gaia_ep_g_std_mmag"]) < 4.0
        and hd24 is not None and fval(hd24["period_d"]) > 1770.0 and fval(hd24["gaia_ep_g_std_mmag"]) < 5.0
    )
    check(
        "09_track_b_clean_giants_and_hd240016",
        b_oth_ok,
        f"525541 scan={s525['scanangle_ampl35_over_err']} f_spec={s525['f_spec_msun']}; 509754 e={s509['eccentricity']} std={s509['gaia_ep_g_std_mmag']}mmag; HD240016 P={hd24['period_d']}d std={hd24['gaia_ep_g_std_mmag']}mmag" if (s525 and s509 and hd24) else "missing",
        results,
    )

    # 10. Live 66-month Gaia DR4 EpochPhotometry quiescence vs Mira/LPV control (DR4 6089044993195125120)
    g12 = read_csv("tables/gold12_bh_blindspot_survivors.csv")
    lpv_ctrl = tb_by_id.get(6089044993195125120)
    min_ng = min(int(r["gaia_ep_n_g"]) for r in g12)
    max_gstd = max(fval(r["gaia_ep_g_std_mmag"]) for r in g12)
    min_span = min(fval(r["gaia_ep_span_yr"]) for r in g12)
    ep_ok = (
        min_ng >= 70 and max_gstd < 15.0 and min_span >= 5.0
        and lpv_ctrl is not None and fval(lpv_ctrl["gaia_ep_g_std_mmag"]) > 800.0 and fval(lpv_ctrl["gaia_ep_g_range_mag"]) > 2.8
    )
    check(
        "10_live_66m_epoch_photometry_vs_mira",
        ep_ok,
        f"Gold 12: N_G>={min_ng}, span>={min_span:.2f}yr, max G_std={max_gstd:.2f}mmag vs rejected Mira 608904 std={lpv_ctrl['gaia_ep_g_std_mmag']}mmag (range {lpv_ctrl['gaia_ep_g_range_mag']}mag)" if lpv_ctrl else "Mira control missing",
        results,
    )

    # 11. Gold 12 Sky Atlas schema, exact 12 unique rows, and ZERO overlaps with Registry (180) & DR4 BH (126)
    req_g12_cols = {"source_id", "ra", "dec", "designation", "phot_g_mean_mag", "distance_pc", "headline", "layman_summary"}
    g12_ids = {int(r["source_id"]) for r in g12}
    g12_ok = (
        len(g12) == 12 and len(g12_ids) == 12
        and req_g12_cols.issubset(set(g12[0].keys()))
        and all(not bval(r["in_published_registry_180"]) and not bval(r["in_dr4_bh_catalog_126"]) for r in g12)
        and all(not bval(r["any_xray_hit"]) and not bval(r["any_radio_hit"]) and not bval(r["vsx_hit"]) for r in g12)
        and all(int(r["openalex_hits"]) == 0 and int(r["arxiv_hits"]) == 0 for r in g12)
        and all(r["headline"].strip() != "" and r["layman_summary"].strip() != "" for r in g12)
    )
    check(
        "11_gold12_sky_atlas_schema_and_zero_overlap",
        g12_ok,
        f"12 unique Gold stars, 0 reg/BH/X-ray/radio/VSX/OpenAlex/arXiv overlaps, Sky Atlas columns complete",
        results,
    )

    # 12. Cutout visual quality & DR4 neighbor isolation invariants
    min_cstd = min(fval(r["cutout_pixel_std"]) for r in g12)
    n_zero_nb3 = sum(1 for r in g12 if int(r["n_dr4_nb_3arcsec"]) == 0)
    cut_ok = min_cstd >= 20.0 and n_zero_nb3 >= 11
    check(
        "12_cutouts_and_dr4_isolation",
        cut_ok,
        f"12/12 non-blank cutouts (min pixel_std={min_cstd:.2f}); {n_zero_nb3}/12 have 0 DR4 neighbors in 3 arcsec (only HD 240016 has faint Delta G=7.01m at 0.78 arcsec)",
        results,
    )

    # 13. Scientific candor: explicit caveat text present for scan-angle and luminous-host stars
    g12_by_id = {int(r["source_id"]): r for r in g12}
    candor_ok = (
        "5.34" in g12_by_id[5327030555499756288]["scientific_caveat"]
        and "3,200" in g12_by_id[5880321024408547200]["scientific_caveat"]
        and "F+F" in g12_by_id[5255418126267148800]["scientific_caveat"]
        and "0.78" in g12_by_id[2008383302396655488]["scientific_caveat"]
    )
    check("13_transparent_scientific_caveats", candor_ok, "Scan-angle, baseline, inner F+F, and HD 240016 0.78 arcsec caveats explicitly documented", results)

    # 14. Metadata validity (.zenodo.json & CITATION.cff & LICENSE)
    zen = json.loads((ROOT / ".zenodo.json").read_text(encoding="utf-8"))
    cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    lic = (ROOT / "LICENSE").read_text(encoding="utf-8")
    meta_ok = (
        zen.get("creators", [{}])[0].get("name") == "Russell, Sean"
        and "AS-044" in zen.get("title", "")
        and zen.get("license") == "MIT"
        and "family-names: Russell" in cff
        and "given-names: Sean" in cff
        and "MIT License" in lic
    )
    check("14_metadata_zenodo_citation_license", meta_ok, "Author=Sean Russell, AS-044 title, MIT license verified", results)

    # 15. Strict LF line endings across all text files (0 CRLF)
    text_exts = {".md", ".json", ".cff", ".csv", ".py", ".txt", ""}
    crlf_files = []
    for p in sorted([q for q in ROOT.rglob("*") if ".git" not in q.parts]):
        if p.is_file() and p.suffix.lower() in text_exts:
            if b"\r\n" in p.read_bytes():
                crlf_files.append(p.relative_to(ROOT).as_posix())
    check("15_strict_lf_line_endings", len(crlf_files) == 0, f"0 CRLF text files (bad={crlf_files})", results)

    # 16. Zero forbidden tokens, em-dashes, prose double-hyphens, or path leaks
    leaks = []
    compiled = [(pat, re.compile(pat, re.IGNORECASE)) for pat in FORBIDDEN_PATTERNS]
    for p in sorted([q for q in ROOT.rglob("*") if ".git" not in q.parts]):
        if p.is_file() and p.suffix.lower() in text_exts:
            txt = p.read_text(encoding="utf-8")
            for pat, rx in compiled:
                if rx.search(txt):
                    leaks.append(f"{p.relative_to(ROOT).as_posix()}:{pat}")
    check("16_zero_forbidden_token_leaks", len(leaks) == 0, f"0 leaks across all archive text files (leaks={leaks})", results)

    n_pass = sum(1 for _, ok, _ in results if ok)
    print(f"\nSUMMARY: {n_pass}/{len(results)} PASS")
    return 0 if n_pass == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
