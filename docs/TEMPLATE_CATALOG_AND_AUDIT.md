# Template Catalog & Schema Integrity Audit (`astro-2026-mim-dose-constraints`)

This catalog is deterministically generated from the 42 unmodified MIM 7.4.5 CSV files in the repository root.

## 1. Byte-Exact Preservation Audit

- **Immutable Clinical Assets Verified:** `42/42` MIM 7.4.5 CSV files + `Puckett_2026_ASTRO_DVH_Compendium.pdf` + `.gitattributes` retain 100% byte-identical SHA-256 hashes relative to the original repository baseline (`0e2286c`).
- **Encoding:** `42/42` CSV files carry UTF-8 BOM (`0xEF 0xBB 0xBF`) and are protected from Git line-ending normalization via `*.csv -text`.
- **Coverage:** `25/25` ASTRO 2026 Appendix E3 tables (`T01`–`T25`), `634` total dose-volume constraints, `136` `ASTRO_MAP_*` placeholder rows (`23` unique identifiers), and `0` schema errors.

## 2. MIM 7.4.5 CSV Schema (24 Columns)

Row 1 declares `"Created in version:","7.4.5"`. Row 2 declares the exact 24 MIM Maestro columns:

`Constraint Name`, `Constraint Type`, `Contours`, `Regex Used`, `Contour Types`, `Dose`, `Dose Units`, `Volume`, `Volume Units`, `Comparison Type`, `Statistic Type`, `Negative Threshold`, `Positive Threshold`, `Conformity Measure`, `Conformity Value`, `Conformity Unit`, `Lookup Table`, `Numerator Type`, `Denominator Type`, `Denominator Value`, `Denominator Unit`, `Numerator is Isodose Volume`, `Denominator is Isodose Volume`, `Priority`

## 3. Complete 42-Template Index

| # | Table | Template CSV Filename | Constraints | `ASTRO_MAP_*` Rows | UTF-8 BOM |
| ---: | --- | --- | ---: | ---: | :---: |
| 1 | `T01a` | `ASTRO2026_T01a_BreastChestWall_RegionalNodes_50to50p4Gy_Conventional_Left.csv` | 17 | 11 | Yes |
| 2 | `T01b` | `ASTRO2026_T01b_BreastChestWall_RegionalNodes_50to50p4Gy_Conventional_Right.csv` | 17 | 11 | Yes |
| 3 | `T02a` | `ASTRO2026_T02a_BreastChestWall_NoRegionalNodes_40p05to42p56Gy_15to16fx_Left.csv` | 8 | 4 | Yes |
| 4 | `T02b` | `ASTRO2026_T02b_BreastChestWall_NoRegionalNodes_40p05to42p56Gy_15to16fx_Right.csv` | 8 | 4 | Yes |
| 5 | `T03a` | `ASTRO2026_T03a_BreastChestWall_RegionalNodes_40p05to42p56Gy_15to16fx_Left.csv` | 18 | 12 | Yes |
| 6 | `T03b` | `ASTRO2026_T03b_BreastChestWall_RegionalNodes_40p05to42p56Gy_15to16fx_Right.csv` | 18 | 12 | Yes |
| 7 | `T04a` | `ASTRO2026_T04a_PartialBreast_30Gy_5fx_Left.csv` | 10 | 0 | Yes |
| 8 | `T04b` | `ASTRO2026_T04b_PartialBreast_30Gy_5fx_Right.csv` | 10 | 0 | Yes |
| 9 | `T05a` | `ASTRO2026_T05a_WholeBreastChestWall_26Gy_5fx_Left.csv` | 7 | 4 | Yes |
| 10 | `T05b` | `ASTRO2026_T05b_WholeBreastChestWall_26Gy_5fx_Right.csv` | 7 | 4 | Yes |
| 11 | `T06a` | `ASTRO2026_T06a_HeadNeck_70Gy_Conventional_Oropharynx_BilateralNeck.csv` | 18 | 7 | Yes |
| 12 | `T06b` | `ASTRO2026_T06b_HeadNeck_70Gy_Conventional_Oropharynx_UnilateralNeck.csv` | 17 | 6 | Yes |
| 13 | `T06c` | `ASTRO2026_T06c_HeadNeck_70Gy_Conventional_Larynx_BilateralNeck.csv` | 17 | 6 | Yes |
| 14 | `T06d` | `ASTRO2026_T06d_HeadNeck_70Gy_Conventional_Larynx_UnilateralNeck.csv` | 16 | 5 | Yes |
| 15 | `T07` | `ASTRO2026_T07_EarlyGlottic_63to65p25Gy_28to29fx.csv` | 10 | 4 | Yes |
| 16 | `T08a` | `ASTRO2026_T08a_Liver_36to60Gy_3fx_Noncirrhotic.csv` | 20 | 2 | Yes |
| 17 | `T08b` | `ASTRO2026_T08b_Liver_36to60Gy_3fx_ChildPughA.csv` | 19 | 1 | Yes |
| 18 | `T09a` | `ASTRO2026_T09a_Liver_40to60Gy_5fx_Noncirrhotic.csv` | 18 | 2 | Yes |
| 19 | `T09b` | `ASTRO2026_T09b_Liver_40to60Gy_5fx_ChildPughA.csv` | 18 | 2 | Yes |
| 20 | `T09c` | `ASTRO2026_T09c_Liver_40to60Gy_5fx_ChildPughB.csv` | 18 | 2 | Yes |
| 21 | `T10a` | `ASTRO2026_T10a_Liver_45to67p5Gy_15fx_Noncirrhotic.csv` | 14 | 1 | Yes |
| 22 | `T10b` | `ASTRO2026_T10b_Liver_45to67p5Gy_15fx_ChildPughA.csv` | 14 | 1 | Yes |
| 23 | `T10c` | `ASTRO2026_T10c_Liver_45to67p5Gy_15fx_ChildPughB.csv` | 14 | 1 | Yes |
| 24 | `T11a` | `ASTRO2026_T11a_Lung_60to70Gy_Conventional_TwoLungs.csv` | 12 | 3 | Yes |
| 25 | `T11b` | `ASTRO2026_T11b_Lung_60to70Gy_Conventional_OneLung.csv` | 12 | 3 | Yes |
| 26 | `T12` | `ASTRO2026_T12_Lung_27to34Gy_1fx_Peripheral.csv` | 21 | 1 | Yes |
| 27 | `T13` | `ASTRO2026_T13_Lung_54Gy_3fx_Peripheral.csv` | 24 | 4 | Yes |
| 28 | `T14` | `ASTRO2026_T14_Lung_48to50Gy_4fx.csv` | 22 | 2 | Yes |
| 29 | `T15` | `ASTRO2026_T15_Lung_50to60Gy_5fx.csv` | 28 | 4 | Yes |
| 30 | `T16` | `ASTRO2026_T16_Lung_60Gy_8fx.csv` | 21 | 2 | Yes |
| 31 | `T17` | `ASTRO2026_T17_Lung_70Gy_10fx.csv` | 16 | 2 | Yes |
| 32 | `T18` | `ASTRO2026_T18_Lung_60Gy_15fx.csv` | 17 | 3 | Yes |
| 33 | `T19` | `ASTRO2026_T19_Prostate_ConventionallyFractionated_1p8to2GyPerFx_74to81Gy.csv` | 14 | 0 | Yes |
| 34 | `T20` | `ASTRO2026_T20_Prostate_ModeratelyHypofractionated_60Gy_20fx.csv` | 13 | 0 | Yes |
| 35 | `T21` | `ASTRO2026_T21_Prostate_70Gy_28fx.csv` | 14 | 0 | Yes |
| 36 | `T22` | `ASTRO2026_T22_ProstateBed_64to72Gy_Conventional.csv` | 13 | 5 | Yes |
| 37 | `T23a` | `ASTRO2026_T23a_Prostate_36p25to40Gy_5fx_RoboticAblative.csv` | 16 | 0 | Yes |
| 38 | `T23b` | `ASTRO2026_T23b_Prostate_36p25to40Gy_5fx_LinacBased.csv` | 16 | 0 | Yes |
| 39 | `T24a` | `ASTRO2026_T24a_Rectal_50to56Gy_Conventional_BowelBag.csv` | 13 | 0 | Yes |
| 40 | `T24b` | `ASTRO2026_T24b_Rectal_50to56Gy_Conventional_BowelLoops.csv` | 13 | 3 | Yes |
| 41 | `T25a` | `ASTRO2026_T25a_Rectal_25Gy_5fx_ShortCourse_BowelBag.csv` | 8 | 0 | Yes |
| 42 | `T25b` | `ASTRO2026_T25b_Rectal_25Gy_5fx_ShortCourse_BowelLoops.csv` | 8 | 2 | Yes |

## 4. Clinical Mapping Placeholders (23 Unique `ASTRO_MAP_*` Contours)

Every placeholder below requires explicit RTSTRUCT mapping inside MIM 7.4.5 before clinical plan evaluation:

- `ASTRO_MAP_Axillary_Target_L`
- `ASTRO_MAP_Axillary_Target_R`
- `ASTRO_MAP_BladderMinusCTVp`
- `ASTRO_MAP_BothLungsMinusGTV_iGTV`
- `ASTRO_MAP_BowelLoops`
- `ASTRO_MAP_Breast_Chest_Wall_Target_L`
- `ASTRO_MAP_Breast_Chest_Wall_Target_R`
- `ASTRO_MAP_ConstrictorMinusCTV`
- `ASTRO_MAP_ContralateralParotid`
- `ASTRO_MAP_ContralateralSubmandibularGland`
- `ASTRO_MAP_IndividualBrachialPlexus`
- `ASTRO_MAP_IndividualCarotid`
- `ASTRO_MAP_IndividualCochlea`
- `ASTRO_MAP_IndividualSubmandibularGland`
- `ASTRO_MAP_Internal_Mammary_Target_L`
- `ASTRO_MAP_Internal_Mammary_Target_R`
- `ASTRO_MAP_LiverMinusGTV_iGTV`
- `ASTRO_MAP_LungsMinusGTV_iGTV`
- `ASTRO_MAP_ProstateBedPTV`
- `ASTRO_MAP_SingleLungMinusGTV_iGTV`
- `ASTRO_MAP_Supraclavicular_Target_L`
- `ASTRO_MAP_Supraclavicular_Target_R`
- `ASTRO_MAP_UninvolvedOralCavity`
