"""Machine-readable board specs, SHA-256 checksums, calibration anchors, and skill scaler."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class BoardSpec:
    board_id: str
    phase: str
    genes: int
    min_cells: int
    max_cells: int
    panel_file: str


BOARDS: tuple[BoardSpec, ...] = (
    BoardSpec("T1:val", "P1/P2 (val)", 32285, 1000, 5118, "T1__val.genes.txt"),
    BoardSpec("T2:embryo:val_interp", "P1/P2 (val)", 498, 583, 5000, "T2__embryo__val_interp.genes.txt"),
    BoardSpec("T2:heart:val_extrap", "P1/P2 (val)", 500, 1000, 25179, "T2__heart__val_extrap.genes.txt"),
    BoardSpec("T2:heart:val_interp", "P1/P2 (val)", 500, 1000, 17616, "T2__heart__val_interp.genes.txt"),
    BoardSpec("T3:gata4", "P1/P2 (val)", 500, 1000, 7449, "T3__gata4.genes.txt"),
    BoardSpec("T1:test", "P3 (test)", 32285, 638, 5118, "T1__test.genes.txt"),
    BoardSpec("T2:heart:test_extrap", "P3 (test)", 500, 1000, 34641, "T2__heart__test_extrap.genes.txt"),
    BoardSpec("T2:embryo:test_interp", "P3 (test)", 497, 1000, 5000, "T2__embryo__test_interp.genes.txt"),
    BoardSpec("T3:bcatenin", "P3 (test)", 500, 1000, 7449, "T3__bcatenin.genes.txt"),
)

DATASET_SHA256: dict[str, tuple[int, str]] = {
    "T1/E8.5_RNA.h5ad": (570917395, "8eab2d0ccaa89f92861b09816b76b6a731b8ed6b5995e4af196d9ed8ff76e504"),
    "T1/E9.5_RNA.h5ad": (589907081, "0296e0043842f944a663f3c11ac1542d1bbee733c1cd657bd56f75af65958361"),
    "T2/E8.25_late.h5ad": (225091568, "d56f94d3e2d719ed3074d86c03eae457ccf90b24145d33300f9958f0e8078593"),
    "T2/E9.5.h5ad": (163640212, "371ca6530e084de2b6cd6703b49d95f4bb59546c9291659809575382a630ee9a"),
    "T2/E6.75.h5ad": (17454701, "ab58b9217d1b9a18b0181f498475a9eb821ac2c92ab2b7e45a623da0e4fffe70"),
    "T2/E7.25.h5ad": (33572151, "c34192a31036b783b97ce1877ac50fc920b39faa3e00dc3c637b3e7e04255ee6"),
    "T2/E8.0.h5ad": (117703446, "17530e23fbfa6a139ff68d0353a489d83790f5b60f036b7d2f58303a1ff8a810"),
    "T2/E8.75.h5ad": (83750668, "149ab6df7c99ad85046c8aebebcf0c43689b3720c59ffb7cc550edcf2f13a83c"),
    "T3/E9.5_mab21l2_ko.h5ad": (457667084, "5b1668ab982e64f7683fbf5f905218fab311c63548de5f5bc18a74f9d4d357e0"),
}

TASK_WEIGHTS: dict[str, dict[str, float]] = {
    "T1": {"de_score": 0.25, "de_direction": 0.25, "mmd_u": 0.30, "variogram": 0.20},
    "T2": {
        "de_score": 0.125,
        "de_direction": 0.125,
        "mmd_u": 0.15,
        "variogram": 0.10,
        "d2_shape": 0.25 / 3.0,
        "occupancy_dice": 0.25 / 3.0,
        "scale_log_ratio": 0.25 / 3.0,
        "neighborhood_mmd": 0.25,
    },
    "T3": {
        "de_score": 0.30,
        "de_direction": 0.25,
        "severity_slope": 0.25,
        "mmd_u": 0.12,
        "variogram": 0.08,
    },
}

# Exact validation calibration anchors: (metric, mode, floor, ceiling)
# mode: "higher" | "lower" | "zero" (two-sided around 0, scored on |m|)
VALIDATION_ANCHORS: dict[str, tuple[tuple[str, str, float, float], ...]] = {
    "T1:val": (
        ("de_score", "higher", 0.0, 0.8464),
        ("de_direction", "higher", 0.0, 0.7901),
        ("mmd_u", "lower", 0.08359, 0.00406),
        ("variogram", "lower", 0.005219, 0.000158),
    ),
    "T2:embryo:val_interp": (
        ("de_score", "higher", 0.0, 0.8413),
        ("de_direction", "higher", 0.0, 0.9185),
        ("mmd_u", "lower", 0.08571, 0.00307),
        ("variogram", "lower", 0.053533, 0.001264),
        ("d2_shape", "lower", 0.05306, 0.00268),
        ("occupancy_dice", "higher", 0.7047, 0.7661),
        ("scale_log_ratio", "zero", -0.3063, 0.0053),
        ("neighborhood_mmd", "lower", 0.21105, 0.01128),
    ),
    "T2:heart:val_extrap": (
        ("de_score", "higher", 0.0, 0.942),
        ("de_direction", "higher", 0.0, 0.9915),
        ("mmd_u", "lower", 0.02455, 0.00011),
        ("variogram", "lower", 0.031712, 0.000696),
        ("d2_shape", "lower", 0.00933, 0.00342),
        ("occupancy_dice", "higher", 0.7747, 0.9465),
        ("scale_log_ratio", "zero", -0.268, 0.0074),
        ("neighborhood_mmd", "lower", 0.07184, 0.0004),
    ),
    "T2:heart:val_interp": (
        ("de_score", "higher", 0.0, 0.8182),
        ("de_direction", "higher", 0.0, 0.9553),
        ("mmd_u", "lower", 0.0207, 0.00087),
        ("variogram", "lower", 0.023828, 0.001021),
        ("d2_shape", "lower", 0.03079, 0.00412),
        ("occupancy_dice", "higher", 0.6748, 0.8796),
        ("scale_log_ratio", "zero", 0.3284, -0.0119),
        ("neighborhood_mmd", "lower", 0.05728, 0.00432),
    ),
    "T3:gata4": (
        ("de_score", "higher", 0.0, 0.8696),
        ("de_direction", "higher", 0.0, 0.9247),
        ("severity_slope", "zero", -6.9078, -0.0088),
        ("mmd_u", "lower", 0.03141, 0.00039),
        ("variogram", "lower", 0.032212, 0.000737),
    ),
}


def skill_score(value: float, floor: float, ceiling: float, mode: str) -> float:
    """Compute VEC hyperbolic skill score in [0, 100] with Floor=50 and Ceiling=100."""
    if mode == "higher":
        d = ceiling - value
        d_floor = abs(ceiling - floor)
    elif mode == "lower":
        d = value - ceiling
        d_floor = abs(ceiling - floor)
    elif mode == "zero":
        d = abs(value) - abs(ceiling)
        d_floor = abs(abs(ceiling) - abs(floor))
    else:
        raise ValueError(f"Unknown mode: {mode!r}")

    if d_floor == 0:
        return 100.0 if d <= 0 else 0.0
    if d <= -d_floor:
        return 100.0
    return 100.0 * min(d_floor / (d_floor + d), 1.0)
