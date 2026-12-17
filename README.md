# ASTRO 2026 DVH Dose Constraints for MIM 7.4.5

[![CI](https://github.com/thanhtaiphys/astro-2026-mim-dose-constraints/actions/workflows/ci.yml/badge.svg)](https://github.com/thanhtaiphys/astro-2026-mim-dose-constraints/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Source Paper](https://img.shields.io/badge/ASTRO%202026-CC%20BY%204.0-0f766e)](https://doi.org/10.1016/j.prro.2025.11.003)

Scenario-specific **MIM Maestro 7.4.5** CSV dose-constraint templates (`42` files, `634` individual constraints) derived from all **25 tables (`T01`–`T25`)** in the **ASTRO 2026 Dose-Volume Histogram Compendium (Appendix E3)**, paired with an automated Python schema integrity validator and complete contour-mapping documentation.

---

## Source Documents

- **Primary Consensus Paper (CC BY 4.0):** [`Puckett_2026_ASTRO_DVH_Compendium.pdf`](Puckett_2026_ASTRO_DVH_Compendium.pdf) — Puckett LL, et al. *Dose-Volume Histogram Compendium of Dose Constraints for Treatment Planning: An ASTRO Consensus Paper*. *Practical Radiation Oncology*. 2026;16:294–317. DOI: [`10.1016/j.prro.2025.11.003`](https://doi.org/10.1016/j.prro.2025.11.003) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)).
- **Official ASTRO Appendix E3 (All 25 Tables):** [DVH Compendium Appendix E3 PDF](https://www.astro.org/ASTRO/media/ASTRO/Patient%20Care%20and%20Research/PDFs/DVH_Compendium_AppendixE3_Tables_2.pdf).

---

## Template Coverage Summary (42 CSV Files · 25 ASTRO Tables · 634 Constraints)

All 42 MIM-ready CSV files reside in the repository root with UTF-8 BOM encoding and binary Git preservation (`*.csv -text` in `.gitattributes`). See [`docs/TEMPLATE_CATALOG_AND_AUDIT.md`](docs/TEMPLATE_CATALOG_AND_AUDIT.md) for the complete 42-file index and all `23` `ASTRO_MAP_*` placeholder contours.

| Anatomical Site Group | ASTRO Tables | CSV Templates | Total Constraints |
| --- | --- | ---: | ---: |
| **Breast / Chest Wall / Partial Breast** | `T01`–`T05` (Left/Right branches) | 10 | 120 |
| **Head & Neck / Early Glottic** | `T06`–`T07` (Oropharynx/Larynx, Bilateral/Unilateral) | 5 | 78 |
| **Liver (3 / 5 / 15 fx)** | `T08`–`T10` (Noncirrhotic, Child-Pugh A/B) | 8 | 135 |
| **Lung (Conventional & SBRT 1–15 fx)** | `T11`–`T18` (Two-Lung/One-Lung, Peripheral) | 9 | 173 |
| **Prostate & Prostate Bed** | `T19`–`T23` (Conventional, Hypofrac, Robotic/LINAC SBRT) | 6 | 86 |
| **Rectal (Conventional & Short-Course)** | `T24`–`T25` (Bowel Bag / Bowel Loops) | 4 | 42 |
| **Total** | **25 Tables (`T01`–`T25`)** | **42** | **634** |

---

## Import & Clinical Verification Workflow in MIM 7.4.5

1. **Select a single matching scenario CSV** for the patient's disease site, prescription, fractionation, and clinical branch (e.g., left/right breast, liver Child-Pugh class, one vs. two lungs, bowel bag vs. bowel loops). Do **not** apply multiple scenario files simultaneously to one plan.
2. In **MIM 7.4.5**, navigate to `Settings → General Preferences → Dose Constraints → Import CSV`.
3. **Map every contour against the actual RTSTRUCT.** Contours prefixed with `ASTRO_MAP_*` (`23` unique identifiers across `136` rows) are intentional placeholders requiring case-specific mapping (e.g., `ASTRO_MAP_BothLungsMinusGTV_iGTV`, `ASTRO_MAP_ContralateralParotid`); they are not pre-evaluated contours.
4. **Verify clinical parameters:** Confirm prescription dose, relative-dose interpretation (`DOSE_UNIT_PERCENT_RX`), structure definitions/exclusions, laterality, and target coverage.
5. **Cross-check before clinical use:** Compare representative MIM DVH metrics against the primary treatment planning system (TPS) and obtain qualified medical physicist and radiation oncologist review before any clinical deployment.

---

## Automated Schema Validation & Testing

A zero-dependency Python 3.10+ validator verifies UTF-8 BOM encoding, the `"Created in version:","7.4.5"` header, all 24 MIM columns, allowed enum codes, numeric parseability, and complete `T01`–`T25` coverage:

```bash
# Validate all 42 CSV templates
python scripts/validate_constraints.py

# Filter by anatomical site or list all 23 ASTRO_MAP_* placeholders
python scripts/validate_constraints.py --site Lung
python scripts/validate_constraints.py --list-placeholders

# Run full pytest & Ruff verification suite
pip install pytest ruff
ruff check scripts tests
pytest -W error -v
```

---

## Repository Structure

```text
astro-2026-mim-dose-constraints/
├── ASTRO2026_T01a_*.csv ... ASTRO2026_T25b_*.csv   # 42 MIM 7.4.5 CSV templates (UTF-8 BOM)
├── Puckett_2026_ASTRO_DVH_Compendium.pdf           # Primary ASTRO 2026 consensus paper (CC BY 4.0)
├── scripts/
│   └── validate_constraints.py                     # Zero-dependency MIM 7.4.5 CSV schema validator
├── tests/
│   └── test_mim_constraints.py                     # Automated schema, completeness & metadata tests
├── docs/
│   └── TEMPLATE_CATALOG_AND_AUDIT.md               # Complete 42-template catalog & integrity audit
├── .github/workflows/ci.yml                        # Automated Ruff + Validator + Pytest CI (Python 3.10–3.13)
├── CITATION.cff                                    # Machine-readable citation metadata (CFF 1.2.0)
├── LICENSE                                         # MIT License (+ CC BY 4.0 third-party notice)
├── .gitattributes                                  # Preserves exact CSV byte encoding (`*.csv -text`)
└── README.md
```

---

## Disclaimer & License

- **Clinical Safety Disclaimer:** Provided strictly as an educational, research, and clinical physics standardization reference. Always verify every dose-volume objective against the published ASTRO consensus guideline, institutional protocols, and primary TPS calculations prior to clinical use.
- **License:** Repository templates, validation scripts, and documentation are released under the [MIT License](LICENSE). The bundled reference article [`Puckett_2026_ASTRO_DVH_Compendium.pdf`](Puckett_2026_ASTRO_DVH_Compendium.pdf) remains licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (`doi:10.1016/j.prro.2025.11.003`).

<!-- canonical-academic-profile-start -->
---

### Author & Canonical Academic Reference

Developed by **Thanh-Tai Duong, Ph.D.** for clinical radiotherapy physics dose-constraint standardization (educational/research reference).

- **Author:** Thanh-Tai Duong, Ph.D. (Thanh Tai Duong · TS. Dương Thanh Tài)
- **Official Website:** [https://thanhtaiduong.com/](https://thanhtaiduong.com/)
- **Publications (69 Records):** [https://thanhtaiduong.com/publications/](https://thanhtaiduong.com/publications/)
- **ORCID:** [0000-0001-7276-8105](https://orcid.org/0000-0001-7276-8105) · **Google Scholar:** [Profile](https://scholar.google.com/citations?hl=en&user=D_fwrx4AAAAJ) · **Web of Science:** [U-9445-2018](https://www.webofscience.com/wos/author/record/U-9445-2018)
<!-- canonical-academic-profile-end -->
