"""Zero-dependency validator and catalog inspector for ASTRO 2026 MIM 7.4.5 CSV templates."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

EXPECTED_VERSION_ROW = ["Created in version:", "7.4.5"]
EXPECTED_COLUMNS = (
    "Constraint Name",
    "Constraint Type",
    "Contours",
    "Regex Used",
    "Contour Types",
    "Dose",
    "Dose Units",
    "Volume",
    "Volume Units",
    "Comparison Type",
    "Statistic Type",
    "Negative Threshold",
    "Positive Threshold",
    "Conformity Measure",
    "Conformity Value",
    "Conformity Unit",
    "Lookup Table",
    "Numerator Type",
    "Denominator Type",
    "Denominator Value",
    "Denominator Unit",
    "Numerator is Isodose Volume",
    "Denominator is Isodose Volume",
    "Priority",
)
ALLOWED_CONSTRAINT_TYPES = frozenset(
    {
        "CONSTRAINT_TYPE_D",
        "CONSTRAINT_TYPE_STATISTIC",
        "CONSTRAINT_TYPE_V",
        "CONSTRAINT_TYPE_V_SPARED",
    }
)
ALLOWED_DOSE_UNITS = frozenset({"DOSE_UNIT_GY", "DOSE_UNIT_PERCENT_RX"})
ALLOWED_VOLUME_UNITS = frozenset({"", "VOLUME_UNIT_ML", "VOLUME_UNIT_PERCENT_CONTOUR_VOL"})
ALLOWED_COMPARISON_TYPES = frozenset(
    {
        "COMPARISON_TYPE_GREATER_THAN",
        "COMPARISON_TYPE_LESS_THAN",
        "COMPARISON_TYPE_NONE",
    }
)
ALLOWED_STATISTIC_TYPES = frozenset({"", "MINMEANMAX_MAX", "MINMEANMAX_MEAN"})


@dataclass(frozen=True)
class TemplateReport:
    """Validation summary for a single MIM 7.4.5 CSV template."""

    filename: str
    table_id: str
    site_key: str
    has_utf8_bom: bool
    constraint_count: int
    placeholder_count: int
    placeholders: list[str]
    errors: list[str]


def validate_csv_file(path: Path) -> TemplateReport:
    """Validate a single MIM 7.4.5 CSV file against strict schema and numeric rules."""
    errors: list[str] = []
    raw = path.read_bytes()
    has_bom = raw.startswith(b"\xef\xbb\xbf")
    if not has_bom:
        errors.append("Missing UTF-8 BOM expected by MIM 7.4.5 CSV import")

    text = raw.decode("utf-8-sig")
    rows = list(csv.reader(text.splitlines()))
    parts = path.stem.split("_")
    table_id = parts[1] if len(parts) > 1 else "UNKNOWN"
    site_key = parts[2] if len(parts) > 2 else "UNKNOWN"

    if len(rows) < 3:
        errors.append(f"Expected >= 3 rows (version, header, constraints), found {len(rows)}")
        return TemplateReport(path.name, table_id, site_key, has_bom, 0, 0, [], errors)

    if rows[0] != EXPECTED_VERSION_ROW:
        errors.append(f"Unexpected version row: {rows[0]!r} != {EXPECTED_VERSION_ROW!r}")

    if tuple(rows[1]) != EXPECTED_COLUMNS:
        errors.append(f"Header mismatch: expected {len(EXPECTED_COLUMNS)} MIM 7.4.5 columns")

    seen_names: set[str] = set()
    placeholders: set[str] = set()
    placeholder_count = 0
    constraint_count = 0

    for row_idx, row in enumerate(rows[2:], start=3):
        constraint_count += 1
        if len(row) != len(EXPECTED_COLUMNS):
            errors.append(f"Line {row_idx}: expected {len(EXPECTED_COLUMNS)} cols, got {len(row)}")
            continue

        name, ctype, contour = row[0].strip(), row[1], row[2].strip()
        dose_s, dose_u, vol_s, vol_u = row[5].strip(), row[6], row[7].strip(), row[8]
        comp_t, stat_t = row[9], row[10]

        if not name:
            errors.append(f"Line {row_idx}: empty Constraint Name")
        elif name in seen_names:
            errors.append(f"Line {row_idx}: duplicate Constraint Name {name!r}")
        else:
            seen_names.add(name)

        if not contour:
            errors.append(f"Line {row_idx}: empty Contours field")
        elif "ASTRO_MAP_" in contour:
            placeholder_count += 1
            placeholders.add(contour)

        if ctype not in ALLOWED_CONSTRAINT_TYPES:
            errors.append(f"Line {row_idx}: unsupported Constraint Type {ctype!r}")
        if dose_u not in ALLOWED_DOSE_UNITS:
            errors.append(f"Line {row_idx}: unsupported Dose Units {dose_u!r}")
        if vol_u not in ALLOWED_VOLUME_UNITS:
            errors.append(f"Line {row_idx}: unsupported Volume Units {vol_u!r}")
        if comp_t not in ALLOWED_COMPARISON_TYPES:
            errors.append(f"Line {row_idx}: unsupported Comparison Type {comp_t!r}")
        if stat_t not in ALLOWED_STATISTIC_TYPES:
            errors.append(f"Line {row_idx}: unsupported Statistic Type {stat_t!r}")

        for label, value_s in (("Dose", dose_s), ("Volume", vol_s)):
            if value_s:
                try:
                    val = float(value_s)
                    if val < 0:
                        errors.append(f"Line {row_idx}: negative {label} ({value_s})")
                except ValueError:
                    errors.append(f"Line {row_idx}: non-numeric {label} ({value_s!r})")

    return TemplateReport(
        filename=path.name,
        table_id=table_id,
        site_key=site_key,
        has_utf8_bom=has_bom,
        constraint_count=constraint_count,
        placeholder_count=placeholder_count,
        placeholders=sorted(placeholders),
        errors=errors,
    )


def validate_directory(root: Path, site_filter: str | None = None) -> dict[str, object]:
    """Validate all ASTRO2026_*.csv files in root."""
    csv_files = sorted(root.glob("ASTRO2026_*.csv"))
    if site_filter:
        needle = site_filter.lower()
        csv_files = [p for p in csv_files if needle in p.name.lower()]

    reports = [validate_csv_file(p) for p in csv_files]
    tables_covered = sorted({r.table_id[:3] for r in reports})
    all_placeholders = sorted({ph for r in reports for ph in r.placeholders})
    total_errors = sum(len(r.errors) for r in reports)
    return {
        "file_count": len(reports),
        "tables_covered_count": len(tables_covered),
        "tables_covered": tables_covered,
        "total_constraints": sum(r.constraint_count for r in reports),
        "total_placeholder_rows": sum(r.placeholder_count for r in reports),
        "unique_placeholders": all_placeholders,
        "total_errors": total_errors,
        "passed": len(reports) > 0 and total_errors == 0,
        "templates": [asdict(r) for r in reports],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate ASTRO 2026 MIM 7.4.5 CSV dose-constraint templates."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Repository root containing ASTRO2026_*.csv files.",
    )
    parser.add_argument(
        "--site",
        type=str,
        default=None,
        help="Optional case-insensitive filename substring filter (e.g. Breast, Lung, Liver).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit full machine-readable JSON validation report.",
    )
    parser.add_argument(
        "--list-placeholders",
        action="store_true",
        help="Print all unique ASTRO_MAP_* contours requiring clinical mapping.",
    )
    args = parser.parse_args(argv)

    summary = validate_directory(args.root, site_filter=args.site)
    if args.json:
        print(json.dumps(summary, indent=2))
    elif args.list_placeholders:
        for ph in summary["unique_placeholders"]:
            print(ph)
    else:
        print(
            f"Validated {summary['file_count']} CSV templates "
            f"({summary['tables_covered_count']} ASTRO tables, "
            f"{summary['total_constraints']} constraints, "
            f"{summary['total_placeholder_rows']} ASTRO_MAP_* placeholder rows, "
            f"{summary['total_errors']} errors)."
        )
        for tpl in summary["templates"]:
            if tpl["errors"]:
                print(f"  FAIL {tpl['filename']}: {tpl['errors']}")

    return 0 if summary["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
