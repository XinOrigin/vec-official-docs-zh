"""Verify doc completeness, board metadata consistency, SHA-256 format, and skill calibration."""

from __future__ import annotations

import re
from pathlib import Path

from vec_docs_zh import BOARDS, DATASET_SHA256, TASK_WEIGHTS, VALIDATION_ANCHORS, skill_score

ROOT = Path(__file__).resolve().parents[1]
DOCS_DIR = ROOT / "docs"


def test_all_five_chinese_docs_and_readme_links_exist():
    expected_docs = (
        "01_overview_and_timeline_zh.md",
        "02_tasks_and_data_contracts_zh.md",
        "03_evaluation_and_calibration_zh.md",
        "04_rules_prizes_agent_track_faq_zh.md",
        "05_glossary_en_zh.md",
    )
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for fname in expected_docs:
        p = DOCS_DIR / fname
        assert p.is_file(), f"Missing doc: {p}"
        assert len(p.read_text(encoding="utf-8").strip()) > 400
        assert f"docs/{fname}" in readme


def test_board_specs_and_sha256_checksums_are_valid():
    assert len(BOARDS) == 9
    assert len({b.board_id for b in BOARDS}) == 9
    for b in BOARDS:
        assert b.min_cells <= b.max_cells
        assert b.panel_file.endswith(".genes.txt")

    assert len(DATASET_SHA256) == 9
    for name, (n_bytes, digest) in DATASET_SHA256.items():
        assert n_bytes > 0, name
        assert re.fullmatch(r"[0-9a-f]{64}", digest), f"Invalid SHA-256 for {name}: {digest}"


def test_task_weights_sum_to_one_and_validation_anchors_map_50_to_100():
    for task, weights in TASK_WEIGHTS.items():
        assert abs(sum(weights.values()) - 1.0) < 1e-9, f"{task} weights do not sum to 1"

    for board_id, rows in VALIDATION_ANCHORS.items():
        for metric, mode, floor, ceiling in rows:
            s_floor = skill_score(floor, floor, ceiling, mode)
            s_ceil = skill_score(ceiling, floor, ceiling, mode)
            assert abs(s_floor - 50.0) < 1e-9, f"{board_id}/{metric} floor -> {s_floor}"
            assert abs(s_ceil - 100.0) < 1e-9, f"{board_id}/{metric} ceiling -> {s_ceil}"
