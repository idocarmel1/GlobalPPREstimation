"""Identify seabird groups in the project's canonical Ecopath model tables."""

import json
from pathlib import Path


_EXPLICIT_SEABIRD_NAMES = {
    "DivingSeabirds",
    "Other seabirds",
    "Pelagic Seabird",
    "Penguins",
    "Sea birds",
    "Seabirds",
    "Seabirds (all)",
    "Seabirds (high discard diet)",
    "Seabirds (low discard diet)",
    "Seabirds - Divers",
    "Seabirds - Surface feeders",
    "SurfaceFeedingSeabirds",
}

_GULF_OF_ALASKA_RPATH = {
    5: "Procellarids",
    6: "Alcids piscivorous",
    7: "Larids",
    8: "Alcids planktivorous",
    10: "Cormorants",
}

# Appendix B documents the species behind the abbreviated source labels.
_CALIFORNIA_CURRENT = {
    60: "Common murre",
    61: "Cassin's auklet",
    62: "Rhino. auklet",
    63: "Tufted Puffin",
    64: "Cali. gull",
    65: "Western Gull",
    66: "Kittiwake",
    67: "Albatross",
    68: "Fulmar",
    69: "Shearwater",
    70: "Leach's S. Petrel",
    86: "Brandt's corm.",
    87: "Double corm.",
    88: "Pelagic cormorant",
    89: "Murrelet",
    90: "Pigeon Guillemot",
    91: "Caspian tern",
    92: "Brown Pelican",
}

_MEDITERRANEAN = {9: "Gull&Cormorant", 10: "Tern"}

# These marine bird identities are documented in the respective models' group
# tables, taxon descriptions, profiles, or retained source taxonomy.
_MODEL_GROUPS = {
    "Aydin2007_Gulf_of_Alaska_1990-1994": {
        19: "Shearwater",
        20: "Murres",
        21: "Kittiwakes",
        22: "Auklets",
        23: "Puffins",
        24: "Fulmars",
        25: "Storm Petrels",
        26: "Cormorants",
        27: "Gulls",
        28: "Albatross Jaeger",
    },
    "Whitehouse2020_Gulf_of_Alaska_1990-1994_Rpath49": _GULF_OF_ALASKA_RPATH,
    "Whitehouse2020_Gulf_of_Alaska_1990-1994_Rpath49_native_balance": _GULF_OF_ALASKA_RPATH,
    "CAL-2016_California_Current_2000-2014": _CALIFORNIA_CURRENT,
    "CAL-2016_California_Current_2000-2014__source": _CALIFORNIA_CURRENT,
    "ICES_WGSAM2016_Baltic_Proper_2004": {2: "FishFeedingBirds"},
    "Piroddi_2022_Mediterranean_1995": _MEDITERRANEAN,
    "Piroddi_2022_Mediterranean_1995_Pooled_Detritus_20261114": _MEDITERRANEAN,
    "BEN2020_Southern_Benguela_1978": {
        40: "African Penguin",
        41: "Cape Gannet",
        42: "Cape Cormorant",
    },
    "077HS_1_Eastern_tropical_Pacific_(1993-1997)": {
        1: "Pursuit birds",
        2: "Grazing birds",
    },
}

# The Banc d'Arguin group combines seabirds with other coastal waterbirds.
# The southern Okhotsk group combines birds with marine mammals.
_MIXED_GROUP_NAMES = {"Coastal birds", "Mammals and birds"}


def documented_seabird_groups(model_path: Path | str) -> tuple[dict[int, str], dict[int, str]]:
    """Return seabird and unresolved mixed groups by exact source sequence and name."""
    model_path = Path(model_path)
    groups = json.loads(model_path.read_text(encoding="utf-8-sig"))["group"]
    model_groups = _MODEL_GROUPS.get(model_path.parent.name, {})
    seabirds = {}
    mixed_groups = {}
    seen = set()

    for group in groups:
        seq = int(group["group_seq"])
        name = group["group_name"]
        if seq in seen:
            raise ValueError(f"Duplicate source group {seq} in {model_path}")
        seen.add(seq)
        if name in _EXPLICIT_SEABIRD_NAMES or model_groups.get(seq) == name:
            seabirds[seq] = name
        elif name in _MIXED_GROUP_NAMES:
            mixed_groups[seq] = name

    return seabirds, mixed_groups
