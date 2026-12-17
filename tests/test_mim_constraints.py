"""Automated schema, completeness, encoding, and metadata tests for ASTRO 2026 MIM 7.4.5 CSVs."""

from __future__ import annotations

import importlib.util
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _load_validator():
    spec = importlib.util.spec_from_file_location(
        "validate_constraints", ROOT / "scripts" / "validate_constraints.py"
    )
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules["validate_constraints"] = mod
    spec.loader.exec_module(mod)
    return mod


_VAL = _load_validator()
EXPECTED_COLUMNS = _VAL.EXPECTED_COLUMNS
validate_directory = _VAL.validate_directory


def test_all_42_csv_templates_and_25_astro_tables_valid() -> None:
    """Every CSV must satisfy MIM 7.4.5 schema, UTF-8 BOM, and numeric validity."""
    summary = validate_directory(ROOT)
    assert summary["passed"] is True
    assert summary["total_errors"] == 0
    assert summary["file_count"] == 42
    assert summary["tables_covered_count"] == 25
    assert summary["tables_covered"] == [f"T{i:02d}" for i in range(1, 26)]
    assert summary["total_constraints"] == 634
    assert summary["total_placeholder_rows"] == 136
    assert len(summary["unique_placeholders"]) == 23
    assert len(EXPECTED_COLUMNS) == 24


def test_gitattributes_protects_csv_binary_preservation() -> None:
    """Ensure .gitattributes keeps *.csv untouched by Git line-ending conversion."""
    gitattr = (ROOT / ".gitattributes").read_text(encoding="utf-8")
    assert "*.csv -text" in gitattr


def test_site_filter_subset_validation() -> None:
    """Filtering by site returns clean non-empty subsets with zero errors."""
    lung = validate_directory(ROOT, site_filter="Lung")
    assert lung["passed"] is True
    assert lung["file_count"] == 9
    assert lung["total_constraints"] == 173


def test_cli_validator_exits_zero() -> None:
    """CLI entry point runs cleanly without errors."""
    proc = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "validate_constraints.py")],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr
    assert "Validated 42 CSV templates" in proc.stdout
    assert "0 errors" in proc.stdout


def test_open_science_metadata_and_source_pdf_present() -> None:
    """Verify LICENSE, CITATION.cff (CFF 1.2.0), and CC BY 4.0 source PDF."""
    assert (ROOT / "Puckett_2026_ASTRO_DVH_Compendium.pdf").is_file()

    lic = (ROOT / "LICENSE").read_text(encoding="utf-8")
    assert "MIT License" in lic
    notice = (ROOT / "NOTICE.md").read_text(encoding="utf-8")
    assert "10.1016/j.prro.2025.11.003" in notice
    assert "CC BY 4.0" in notice

    cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    assert "cff-version: 1.2.0" in cff
    assert "10.1016/j.prro.2025.11.003" in cff
    assert "0000-0001-7276-8105" in cff
