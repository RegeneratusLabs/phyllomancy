"""Controlled vocabularies for the leaf diagnosis engine.

Everything the vision model is allowed to say, everything the questionnaire can
supply, and the small amount of crop knowledge needed to build a differential.

The vocabularies are deliberately small. A one-billion-parameter VLM choosing
from twelve patterns is more reliable than the same model writing free prose;
the deterministic engine does the reasoning.
"""

from __future__ import annotations

# --------------------------------------------------------------------------- #
# Crops
# --------------------------------------------------------------------------- #

CROPS: dict[str, dict] = {
    "apple": {"name": "Apple", "latin": "Malus domestica", "aliases": ["malus"]},
    "blueberry": {"name": "Blueberry", "latin": "Vaccinium spp.", "aliases": []},
    "cherry": {"name": "Cherry", "latin": "Prunus spp.", "aliases": []},
    "peach": {"name": "Peach / nectarine", "latin": "Prunus persica", "aliases": ["nectarine"]},
    "grape": {"name": "Grape", "latin": "Vitis vinifera", "aliases": ["vine"]},
    "strawberry": {"name": "Strawberry", "latin": "Fragaria x ananassa", "aliases": []},
    "raspberry": {"name": "Raspberry", "latin": "Rubus idaeus", "aliases": []},
    "tomato": {"name": "Tomato", "latin": "Solanum lycopersicum", "aliases": []},
    "potato": {"name": "Potato", "latin": "Solanum tuberosum", "aliases": []},
    "pepper": {"name": "Pepper / chilli", "latin": "Capsicum spp.", "aliases": ["chilli", "chili", "capsicum", "bell pepper"]},
    "eggplant": {"name": "Eggplant / brinjal", "latin": "Solanum melongena", "aliases": ["brinjal", "aubergine"]},
    "cucumber": {"name": "Cucumber", "latin": "Cucumis sativus", "aliases": []},
    "squash": {"name": "Squash / pumpkin / melon", "latin": "Cucurbita and Cucumis spp.", "aliases": ["zucchini", "pumpkin", "melon", "courgette"]},
    "corn": {"name": "Maize / corn", "latin": "Zea mays", "aliases": ["maize", "sweetcorn"]},
    "wheat": {"name": "Wheat", "latin": "Triticum aestivum", "aliases": []},
    "rice": {"name": "Rice", "latin": "Oryza sativa", "aliases": ["paddy"]},
    "soybean": {"name": "Soybean", "latin": "Glycine max", "aliases": ["soya"]},
    "cassava": {"name": "Cassava", "latin": "Manihot esculenta", "aliases": ["yuca", "manioc"]},
    "citrus": {"name": "Citrus", "latin": "Citrus spp.", "aliases": ["orange", "lemon", "lime", "mandarin", "grapefruit"]},
    "lettuce": {"name": "Lettuce", "latin": "Lactuca sativa", "aliases": []},
    "brassica": {"name": "Cabbage / broccoli / kale", "latin": "Brassica oleracea", "aliases": ["cabbage", "broccoli", "cauliflower", "kale", "bok choy"]},
    "okra": {"name": "Okra", "latin": "Abelmoschus esculentus", "aliases": ["lady finger", "bhindi"]},
    "bean": {"name": "Bean / pea / legume", "latin": "Phaseolus, Pisum, Vigna spp.", "aliases": ["beans", "pea", "peas", "long bean", "cowpea", "mung"]},
    "cotton": {"name": "Cotton", "latin": "Gossypium spp.", "aliases": []},
    "coffee": {"name": "Coffee", "latin": "Coffea spp.", "aliases": []},
    "tea": {"name": "Tea", "latin": "Camellia sinensis", "aliases": []},
    "banana": {"name": "Banana / plantain", "latin": "Musa spp.", "aliases": ["plantain"]},
    "mango": {"name": "Mango", "latin": "Mangifera indica", "aliases": []},
    "sugarcane": {"name": "Sugarcane", "latin": "Saccharum officinarum", "aliases": []},
    "onion": {"name": "Onion / garlic / allium", "latin": "Allium spp.", "aliases": ["garlic", "leek"]},
    "sunflower": {"name": "Sunflower", "latin": "Helianthus annuus", "aliases": []},
    "grape": {"name": "Grape", "latin": "Vitis vinifera", "aliases": ["vine"]},
    "tobacco": {"name": "Tobacco", "latin": "Nicotiana tabacum", "aliases": []},
}

CROP_ALIASES: dict[str, str] = {}
for _cid, _c in CROPS.items():
    CROP_ALIASES[_cid] = _cid
    for _a in _c["aliases"]:
        CROP_ALIASES[_a.lower()] = _cid


def normalize_crop(raw: str | None) -> str | None:
    if not raw:
        return None
    key = raw.strip().lower().replace("_", " ")
    if key in CROP_ALIASES:
        return CROP_ALIASES[key]
    for alias, cid in CROP_ALIASES.items():
        if alias and (alias in key or key in alias) and len(key) > 2:
            return cid
    return None


# --------------------------------------------------------------------------- #
# Condition types
# --------------------------------------------------------------------------- #

TYPES = {
    "fungal": "Fungal disease",
    "bacterial": "Bacterial disease",
    "viral": "Viral disease",
    "oomycete": "Water-mould disease",
    "pest": "Arthropod pest",
    "nutrient": "Nutrient disorder",
    "abiotic": "Environmental / abiotic",
    "healthy": "No problem detected",
}

# --------------------------------------------------------------------------- #
# Symptom tags
# --------------------------------------------------------------------------- #

# Each tag has a human label, the visual question it answers, and the body
# region it belongs to. Tags are the only symptom facts the engine accepts.
TAGS: dict[str, dict] = {
    # colour / distribution
    "interveinal_chlorosis": {"label": "Yellowing between veins, veins stay green", "group": "pattern"},
    "uniform_chlorosis": {"label": "Even yellowing or paling of the whole leaf", "group": "pattern"},
    "marginal_necrosis": {"label": "Brown, dead tissue at leaf margins", "group": "pattern"},
    "necrotic_spots": {"label": "Dead brown or black spots", "group": "lesion"},
    "dark_spots": {"label": "Dark spots or blotches", "group": "lesion"},
    "target_rings": {"label": "Concentric rings inside a lesion", "group": "lesion"},
    "yellow_halo": {"label": "Yellow halo around a lesion", "group": "lesion"},
    "water_soaked": {"label": "Water-soaked, greasy or translucent lesions", "group": "lesion"},
    "angular_lesion": {"label": "Angular lesions bounded by veins", "group": "lesion"},
    "rectangular_lesion": {"label": "Long rectangular lesions between veins", "group": "lesion"},
    "cigar_lesion": {"label": "Long cigar-shaped lesion", "group": "lesion"},
    "diamond_lesion": {"label": "Diamond or spindle-shaped lesion", "group": "lesion"},
    "v_shape_lesion": {"label": "V-shaped yellow lesion opening from the margin", "group": "lesion"},
    "vein_blackening": {"label": "Blackened veins", "group": "lesion"},
    "blotchy_mottle": {"label": "Blotchy, asymmetric yellow/green mottle", "group": "pattern"},
    "mosaic": {"label": "Mosaic or mottled light/dark green pattern", "group": "pattern"},
    "powdery_white": {"label": "White powdery coating on the upper surface", "group": "sign"},
    "downy_underside": {"label": "Fuzzy grey/purple growth on the underside", "group": "sign"},
    "rust_pustules": {"label": "Orange/brown powdery pustules", "group": "sign"},
    "white_fuzz": {"label": "White fuzzy mould", "group": "sign"},
    "grey_fuzz": {"label": "Grey fuzzy mould", "group": "sign"},
    "sooty_mold": {"label": "Black sooty coating", "group": "sign"},
    "honeydew": {"label": "Sticky honeydew", "group": "sign"},
    "webbing": {"label": "Fine silk webbing", "group": "sign"},
    "stippling": {"label": "Fine pale dots or stippling", "group": "pattern"},
    "silvering": {"label": "Silvery or bronze scarred surface", "group": "pattern"},
    "bronzing": {"label": "Bronze or purplish discolouration", "group": "pattern"},
    "mining": {"label": "Winding pale trails inside the leaf", "group": "sign"},
    "holes": {"label": "Chewed holes in the leaf", "group": "sign"},
    "skeletonized": {"label": "Leaf tissue eaten leaving veins", "group": "sign"},
    "galls": {"label": "Galls or swellings", "group": "sign"},
    "oedema": {"label": "Corky blisters, usually on the underside", "group": "sign"},
    "sunscald": {"label": "Papery bleached patch on the exposed side", "group": "sign"},
    "curl_distortion": {"label": "Curled, cupped or distorted leaves", "group": "pattern"},
    "leaf_roll": {"label": "Leaf rolling or folding", "group": "pattern"},
    "stunting": {"label": "Stunted growth", "group": "pattern"},
    "wilting": {"label": "Wilting despite adequate water", "group": "pattern"},
    "dieback": {"label": "Shoot or twig dieback", "group": "pattern"},
    "cankers": {"label": "Sunken cankers on stems or fruit", "group": "sign"},
    "soft_rot": {"label": "Soft, mushy rot", "group": "sign"},
    "premature_drop": {"label": "Premature leaf or fruit drop", "group": "pattern"},
    "purple_tint": {"label": "Purple or reddish tint", "group": "pattern"},
    "thick_green": {"label": "Unusually thick, dark green leaves", "group": "pattern"},
    "black_leg": {"label": "Blackened stem at soil level (seedling)", "group": "sign"},
    "flower_damage": {"label": "Flower damage or blight", "group": "sign"},
    "fruit_damage": {"label": "Fruit lesions or damage", "group": "sign"},
    "asymmetric": {"label": "Affects one side of the leaf or scattered plants", "group": "distribution"},
    "bilateral_symmetry": {"label": "Same pattern on both sides of the midrib and many leaves", "group": "distribution"},
    "old_leaves_first": {"label": "Worst on older, lower leaves", "group": "position"},
    "young_leaves_first": {"label": "Worst on young, upper leaves or growing tips", "group": "position"},
    "visible_insects": {"label": "Insects visible without a lens", "group": "sign"},
    "frass": {"label": "Insect droppings or sawdust", "group": "sign"},
    "eggs_or_skins": {"label": "Eggs, cast skins or mummies", "group": "sign"},
}

TAG_IDS = tuple(TAGS)

# The subset offered to the vision model (keeps the schema small).
VISION_PATTERNS = {
    "interveinal_chlorosis": "yellowing between green veins",
    "uniform_paling": "even yellowing / paling",
    "marginal_browning": "brown or dead leaf margins/tips",
    "spots": "distinct spots or blotches",
    "concentric_rings": "spots with concentric rings",
    "water_soaked": "water-soaked / greasy lesions",
    "powdery_coating": "white powdery coating",
    "fuzzy_growth": "fuzzy mould, especially underneath",
    "rust_pustules": "orange/brown powdery pustules",
    "mosaic_mottle": "mosaic / mottled light-dark pattern",
    "distortion": "curled, cupped or distorted growth",
    "stippling": "fine pale stippling / bronzing",
    "mining": "pale winding trails",
    "holes": "chewed holes",
    "none": "no clear pattern",
}

VISION_SIGNS = {
    "powdery_coating": "white powder on the upper surface",
    "downy_growth": "grey/purple fuzz underneath",
    "rust_pustules": "rust-coloured pustules",
    "sooty_mould": "black sooty coating",
    "honeydew": "sticky honeydew",
    "webbing": "fine silk webbing",
    "insects": "insects visible",
    "frass": "frass / droppings",
    "silk": "silk or rolled leaves",
    "oozing": "bacterial ooze",
    "galls": "galls or blisters",
    "none": "none visible",
}

VISION_COLORS = ("yellow", "brown", "black", "white", "grey", "orange", "red_purple", "tan", "green", "mixed")

VISION_AGES = ("old_leaves", "young_leaves", "mixed", "unknown")

# pattern -> internal tags
PATTERN_TAGS = {
    "interveinal_chlorosis": ["interveinal_chlorosis"],
    "uniform_paling": ["uniform_chlorosis"],
    "marginal_browning": ["marginal_necrosis"],
    "spots": ["necrotic_spots", "dark_spots"],
    "concentric_rings": ["necrotic_spots", "target_rings"],
    "water_soaked": ["water_soaked"],
    "powdery_coating": ["powdery_white"],
    "fuzzy_growth": ["downy_underside"],
    "rust_pustules": ["rust_pustules"],
    "mosaic_mottle": ["mosaic", "blotchy_mottle"],
    "distortion": ["curl_distortion", "leaf_roll"],
    "stippling": ["stippling", "bronzing"],
    "mining": ["mining"],
    "holes": ["holes"],
    "none": [],
}

SIGN_TAGS = {
    "powdery_coating": ["powdery_white"],
    "downy_growth": ["downy_underside"],
    "rust_pustules": ["rust_pustules"],
    "sooty_mould": ["sooty_mold"],
    "honeydew": ["honeydew"],
    "webbing": ["webbing"],
    "insects": ["visible_insects"],
    "frass": ["frass"],
    "silk": ["webbing", "holes"],
    "oozing": ["water_soaked"],
    "galls": ["galls"],
    "none": [],
}

# Questionnaire options -> internal context keys
CONTEXT_OPTIONS = {
    "weather": {
        "cool_wet": "Cool and wet",
        "warm_wet": "Warm and wet / humid",
        "warm_dry": "Hot and dry",
        "cool_dry": "Cool and dry",
        "variable": "Variable / unsure",
    },
    "soil": {
        "unknown": "Not sure",
        "clay": "Heavy clay / slow drainage",
        "sandy": "Sandy / fast draining",
        "loam": "Loam",
        "compacted": "Compacted or waterlogged",
        "saline": "Saline or salty irrigation",
        "high_ph": "Alkaline soil (pH above 7)",
        "low_ph": "Acid soil (pH below 6)",
        "low_om": "Low organic matter / worn-out soil",
    },
    "management": {
        "unknown": "Not sure",
        "high_n": "Recently fed a lot of nitrogen",
        "recent_manure": "Fresh manure or compost applied",
        "overhead": "Overhead irrigation",
        "dense": "Dense canopy / poor airflow",
        "greenhouse": "Greenhouse or indoors",
        "monoculture": "Same crop in the same ground for years",
        "no_rotation": "No rotation",
    },
    "distribution": {
        "unknown": "Not sure",
        "patchy": "Patchy — some plants or one side",
        "uniform": "Uniform — most plants look the same",
        "edge": "Worse at the field edge or near a road",
        "low_spot": "Worse in a low or wet spot",
    },
}

# --------------------------------------------------------------------------- #
# Nutrient facts used by the report layer
# --------------------------------------------------------------------------- #

NUTRIENTS: dict[str, dict] = {
    "N": {
        "name": "Nitrogen",
        "mobile": True,
        "role": "Proteins, chlorophyll, growth. Deficiency pales older leaves first; excess makes soft, lush growth that favours aphids and mildews.",
        "test": "Soil nitrate (or leaf total N) plus organic matter; check drainage and root health before adding more.",
    },
    "P": {
        "name": "Phosphorus",
        "mobile": True,
        "role": "Energy transfer and roots. Deficiency stunts plants and tints older leaves purple, but cold soil causes the same colour without deficiency.",
        "test": "Soil Olsen/Colwell P (or leaf P). On calcareous soil, P is fixed and rock phosphate will not help quickly.",
    },
    "K": {
        "name": "Potassium",
        "mobile": True,
        "role": "Turgor, water regulation, enzyme activation, phenolic defence. Deficiency burns leaf margins on older leaves and weakens stems.",
        "test": "Exchangeable soil K and EC. High sodium or salinity can mimic K deficiency.",
    },
    "Ca": {
        "name": "Calcium",
        "mobile": False,
        "role": "Cell walls and membranes. Deficiency distorts new growth and causes tipburn, blossom-end rot and bitter pit; it is usually a delivery problem, not a soil supply problem.",
        "test": "Soil pH and Ca, plus fruit/tissue Ca. Check irrigation consistency and root health.",
    },
    "Mg": {
        "name": "Magnesium",
        "mobile": True,
        "role": "Chlorophyll centre. Deficiency yellows between the veins of older leaves; excess K or Ca can induce it.",
        "test": "Exchangeable soil Mg and Ca:Mg ratio, plus leaf Mg.",
    },
    "S": {
        "name": "Sulfur",
        "mobile": False,
        "role": "Proteins, glucosinolates and defence compounds. Deficiency pales young leaves evenly, unlike N which starts old.",
        "test": "Soil sulfate-S and organic matter; leaf S if available.",
    },
    "Fe": {
        "name": "Iron",
        "mobile": False,
        "role": "Chlorophyll synthesis and electron transport. Deficiency gives clean interveinal chlorosis on young leaves, common on high-pH soil.",
        "test": "Soil pH first; leaf Fe is unreliable. High bicarbonate or waterlogging induces it.",
    },
    "Mn": {
        "name": "Manganese",
        "mobile": False,
        "role": "Water-splitting in photosystem II and defence enzymes. Deficiency is interveinal chlorosis on young leaves, often with necrotic flecks.",
        "test": "Soil pH and leaf Mn; high pH and high organic matter reduce availability.",
    },
    "Zn": {
        "name": "Zinc",
        "mobile": False,
        "role": "Enzyme cofactor and auxin synthesis. Deficiency gives small, narrow, mottled new leaves and short internodes.",
        "test": "Soil and leaf Zn; high pH and high P reduce uptake.",
    },
    "B": {
        "name": "Boron",
        "mobile": False,
        "role": "Cell wall cross-linking and pollen fertility. Deficiency distorts growing points and hollows stems; the safe range is narrow.",
        "test": "Soil hot-water B and leaf B. Never guess a rate — deficiency and toxicity look similar.",
    },
    "Cu": {
        "name": "Copper",
        "mobile": False,
        "role": "Enzyme cofactor and lignin. Deficiency causes distorted young leaves and dieback; copper accumulates in soil.",
        "test": "Soil and leaf Cu; only correct a documented deficiency.",
    },
    "Mo": {
        "name": "Molybdenum",
        "mobile": True,
        "role": "Nitrate reductase. Deficiency resembles N deficiency and is most common on acid soil.",
        "test": "Soil pH first. Lime usually fixes it; Mo fertilizer is a last resort and needs a test.",
    },
    "Si": {
        "name": "Silicon",
        "mobile": False,
        "role": "Epidermal strengthening and induced defence. Best supported in rice, wheat, cucumber and sugarcane; most dicots accumulate little.",
        "test": "Soil Si (or plant Si) where the crop is known to respond. Do not treat Si as a universal fungicide.",
    },
}

# Crops for which silicon amendment has meaningful field support.
SI_RESPONSIVE = {"rice", "wheat", "cucumber", "sugarcane"}


def crop_name(cid: str | None) -> str:
    if cid and cid in CROPS:
        return CROPS[cid]["name"]
    return "Unknown crop"
