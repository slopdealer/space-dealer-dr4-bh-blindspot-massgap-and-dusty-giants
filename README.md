# Massive Unseen Companions to M/K Dwarfs and Dusty Galactic-Plane Giants Outside the Gaia DR4 Black-Hole Catalogue (AS-044)

> **Wording revised 9 December 2026.** The title and summary now state what was measured and credit earlier work. Earlier archived versions keep the title they were published under.

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)
**Study ID:** AS-044
**License:** MIT
**Paper URL:** https://slopdealer.com/research/papers/as-044/

> **Correction notice (9 December 2026).** Prior designations are credited for 1 catalogued object; 1 cross-reference to earlier studies is added. See the [notice at the end of this file](#correction-notice-9-december-2026) and `tables/prior_identifications_20261209.csv`. The text, tables and figures of this release are otherwise unchanged, and the archived Zenodo record predates this notice.

> **Standard checks notice (9 December 2026).** Notes are added for 5 objects. See the [notice in this file](#standard-checks-notice-9-december-2026) and `tables/standard_checks_20261209.csv`. The text, tables and figures of this release are otherwise unchanged, and the archived Zenodo record predates this notice.

## Overview

This open-data publication archive accompanies Space Dealer Study AS-044. Through a two-track 100% all-sky ESA Gaia Data Release 4 (DR4) systematic census, AS-044 exposes and sweeps both major blind spots of the official 126-star black-hole catalog `gaiadr4.bh_two_body_orbit`, delivering a zero-overlap **Gold 12 Portfolio** (`0` overlap with the `180`-ID Space Dealer Published Discovery Registry and `0` overlap with the `126`-ID `gaiadr4.bh_two_body_orbit` catalog):

1. **Track A (Lower-Mass-Gap M/K-Dwarf Blind Spot, `217` All-Sky Stars -> `5` Gold):** Audits every low-mass main-sequence primary (`m1 <= 0.85 M_sun` or `M_G >= 5.0`) with `m2 >= 2.0 M_sun` in `gaiadr4.nss_masses`, blindly recovering `29` official DR4 BH rows (`10` `CL=1/2`, `19` ESA-refuted `CL=3`), exposing a `40`-star `P < 150 d` ecliptic-pole precession-alias trap (`27/40 = 67.5%` at `|ecl_lat| > 60 deg`, `5.0x` isotropic excess), eliminating `100` luminous-companion-allowed `ORBITAL_LIA_M1` solutions and `3` close `< 3"` optical blends, and isolating **5 uncatalogued, visually isolated (`0` DR4 neighbors in `6"`, `4/5` with `0` in `15"`), twin-MS-excluded lower-mass-gap M/K-dwarf dark-remnant binaries**. Anchored by **Crown Jewel #1, `Gaia DR4 3529448096281322368`** (`0.46 M_sun` isolated M0/M1V dwarf at `b = +50.74 deg`, `P = 677.7 d`, `e = 0.384`, `sig = 14.9`, `scanangle = 0.72`, `nss_masses m2 = 2.63 [2.08, 3.40] M_sun`, `M_W1 = +5.24` excluding single/twin/triple MS by `12x-115x`, `11.37 mmag` flat across `70` Gaia epochs) plus four eccentric (`e = 0.63-0.79`) K-dwarf siblings (`DR4 1339962382546739072`, `170638951891228800`, `880143291210905600`, `1196807244218107136`).
2. **Track B (Dusty Galactic-Plane `nss_masses`-Omitted Blind Spot & Massive OB Follow-Up, `11,369` `AstroSpectroSB1` + `441` `Orbital` -> `144` Audited -> `7` Gold):** Quantifies the `5.51%` (`627/11,369`) all-sky `nss_masses` omission rate on high-mass `AstroSpectroSB1` orbits, rising `5.9x` from `1.8%` at `BP - RP < 1.5` to `10.6%` at `BP - RP = 2.5-3.5`, `66.7%` at `BP - RP >= 5.0`, and `100%` (`6/6`) whenever Galactic-plane dust forces broadband `teff = NULL`. Blindly recovers sole official `teff = NULL` benchmark `Gaia-BHOI-046` while delivering **6 uncatalogued dusty-plane dark-remnant candidates** plus runaway bow-shock B1.5 II supergiant follow-up **`HD 240016` (`DR4 2008383302396655488`, `m2 = 9.5-27.7 M_sun`, `4.59 mmag` flat)**, led by **Crown Jewel #2, `Gaia DR4 5327030555499756288`** (`b = -0.60 deg`, `teff = NULL`, `ap_rvs Teff = 4,964 K`, `20.8-sigma` `AstroSpectroSB1` with `44` RVS transits, `AMF = 2.368 M_sun`, `f_spec = 0.950 M_sun`, `0.56-sigma` astrometric-spectroscopic darkness match, `m2 = 3.66-4.29 M_sun`, scan-angle-independent edge-on floor `2.45 M_sun`, and `4.67 mmag` flat 66-month `EpochPhotometry` contrasting directly against a `2.91 mag` Mira/LPV impostor control `DR4 6089044993195125120`).

## Repository Contents

- `tables/gold12_bh_blindspot_survivors.csv`: Curated **Gold 12** portfolio (`5` Track A + `7` Track B) with Sky Atlas coordinates/summaries, Monte Carlo posteriors, infrared darkness margins, scan-angle diagnostics, `i = 90 deg` spectroscopic floors, 66-month Gaia `EpochPhotometry`, exact DR4 `15"` isolation counts, cutout metrics, and transparent caveats.
- `tables/as044_track_a_massgap_audit.csv`: Complete `217`-row all-sky Track A attrition audit accounting for `100%` of low-mass `m2 >= 2.0 M_sun` `nss_masses` binaries.
- `tables/as044_track_b_dusty_nss_masses_blindspot.csv`: Complete `144`-row Track B high-mass blind-spot audit covering all `6` `teff = NULL` `AstroSpectroSB1` stars, `nss_masses`-omitted giants, LPV/Mira controls, close blends, `11` Tier-2 siblings, `6` Gold dusty candidates, and `HD 240016`.
- `figures/fig1_bh_blindspots_massgap_and_dusty_plane.png`: Track A `M_W1` twin/triple-MS exclusion plane paired with Track B `(AMF, f_spec)` omission map and dust-reddening inset (`300` DPI).
- `figures/fig2_live_66m_gaia_epoch_photometry_and_mc_masses.png`: Live 66-month ESA Gaia DR4 `EpochPhotometry` quiescence curves vs. `2.91 mag` Mira/LPV impostor control, paired with `10,000`-draw Monte Carlo mass posteriors and scan-angle-free `i = 90 deg` floors (`300` DPI).
- `figures/gold12_bh_blindspot_cutout_sheet.png`: `12`-panel `30" x 30"` optical sky cutout sheet (`min pixel_std = 23.0`, `0` blank tiles, `300` DPI).
- `verify_as044.py`: Standalone pure-Python-standard-library verification suite (`16/16` checks; zero third-party dependencies).
- `manifest.json`: LF-normalized SHA-256 checksums for all archive files.
- `.zenodo.json`, `CITATION.cff`, `LICENSE`: Zenodo metadata, citation metadata, and MIT License.

## Verification

Run the standalone pure-stdlib verification script from the archive root:

```bash
python3 verify_as044.py
```

Expected output: `SUMMARY: 16/16 PASS`.

## Correction notice (9 December 2026)

An error was found in the automated SIMBAD lookup used across this programme: it could miss existing identifications. Every catalogue object from this study has now been re-checked against SIMBAD within 3 arcseconds. Of the 1 object with a specific SIMBAD type or at least five references: **1** is a catalogued object for which this study reports a property not listed in SIMBAD; its status is unchanged and the prior designation is credited below. 1 object presented in this study was also reported in an earlier study of this programme. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `tables/prior_identifications_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | SIMBAD identifier | SIMBAD type | References | Status and note |
| --- | --- | --- | --- | --- | --- |
| `2008383302396655488` | HD 240016 (Gaia DR4 2008383302396655488) | HD 240016 | star | 23 | Status unchanged. Named in the original text as HD 240016. |

Object also reported in an earlier study of this programme:

- `3529448096281322368`: first reported in AS-014 (https://slopdealer.com/research/papers/as-014/).

## Standard checks notice (9 December 2026)

Every catalogue object of this programme has been re-examined with a set of standard astronomical checks: orbit and velocity consistency, lens geometry, contamination of the image by neighbouring sources, and comparison with catalogues published by other groups. 5 objects of this study are affected: for **5** a note is added and the status is unchanged. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `tables/standard_checks_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | Note |
| --- | --- | --- | --- |
| `1196807244218107136` | Gaia DR4 1196807244218107136 | Unchanged: Under Review (No Velocity Constraint) | The astrometric orbit fails the period-dependent parallax-significance cut (S/N 11.3, needs 23.8), and the companion mass assumes the primary mass; radial velocities are needed. The Gaia orbit does not meet the Halbwachs et al. (2023) reliability cuts, which were set for the previous Gaia release (parallax significance 11.3 against 23.8 needed), so it is a lower-confidence orbit. |
| `1339962382546739072` | Gaia DR4 1339962382546739072 | Unchanged: Under Review (No Velocity Constraint) | The astrometric orbit fails the period-dependent parallax-significance cut (S/N 16.4, needs 25.4), and the companion mass assumes the primary mass; radial velocities are needed. The Gaia orbit does not meet the Halbwachs et al. (2023) reliability cuts, which were set for the previous Gaia release (parallax significance 16.4 against 25.4 needed), so it is a lower-confidence orbit. |
| `170638951891228800` | Gaia DR4 170638951891228800 | Unchanged: Under Review (No Velocity Constraint) | The astrometric orbit fails the period-dependent parallax-significance cut (S/N 7.3, needs 17.0); faint, high-eccentricity orbit-only solutions are the class most prone to spurious fits. The Gaia orbit does not meet the Halbwachs et al. (2023) reliability cuts, which were set for the previous Gaia release (parallax significance 7.3 against 17.0 needed), so it is a lower-confidence orbit. |
| `3529448096281322368` | Gaia DR4 3529448096281322368 | Unchanged: Under Review (No Velocity Constraint) | The astrometric orbit fails the period-dependent parallax-significance cut (S/N 9.4, needs 29.5) and the mass assumes a 0.46 Msun primary; first reported in AS-014. The Gaia orbit does not meet the Halbwachs et al. (2023) reliability cuts, which were set for the previous Gaia release (parallax significance 9.4 against 29.5 needed), so it is a lower-confidence orbit. |
| `880143291210905600` | Gaia DR4 880143291210905600 | Unchanged: Under Review (No Velocity Constraint) | The astrometric orbit fails the period-dependent parallax-significance cut (S/N 11.5, needs 16.3), and the companion mass assumes the primary mass. The Gaia orbit does not meet the Halbwachs et al. (2023) reliability cuts, which were set for the previous Gaia release (parallax significance 11.5 against 16.3 needed), so it is a lower-confidence orbit. |

## Acknowledgements

This work uses public data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC); the SIMBAD database and the VizieR catalogue service, operated at CDS, Strasbourg. Earlier designations and papers for individual objects are credited in the tables and notes above.
