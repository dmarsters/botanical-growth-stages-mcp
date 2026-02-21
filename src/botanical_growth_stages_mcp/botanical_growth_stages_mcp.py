"""
Botanical Growth Stages MCP Server

Three-layer architecture for zero-cost botanical aesthetic composition:
- Layer 1: Pure taxonomy (growth stages, plant morphology, seasonal cycles, biomes)
- Layer 2: Deterministic mapping (intent → parameters, phenology, vocabulary)
- Layer 3: Claude synthesis interface

Phase 2.6: Rhythmic presets with 5 curated oscillation patterns
    - seasonal_cycle (16):       winter_dormant ↔ summer_canopy (full annual arc)
    - bloom_pulse (22):          tight_bud ↔ full_bloom (flowering oscillation)
    - succession_wave (30):      bare_soil ↔ old_growth (ecological succession, LCM hub)
    - deciduous_breathing (18):  autumn_senescence ↔ spring_flush (leaf cycle)
    - fruit_pendulum (24):       full_bloom ↔ fruit_heavy (reproductive arc)

Phase 2.7: Attractor visualization prompt generation
    - 7 discovered/curated attractor presets from Tier 4D analysis

Complements Patina & Weathering: patina tracks material decay over time,
botanical growth tracks biological construction over time. Together they
represent the full Temporal axis — entropy AND negentropy.

Based on plant phenology, ecological succession theory, forestry science,
and botanical illustration tradition.
"""

from fastmcp import FastMCP
import json
import math
import re
from typing import Dict, List, Any, Optional

mcp = FastMCP("Botanical Growth Stages")


# ============================================================================
# LAYER 1: BOTANICAL TAXONOMY (0 TOKENS)
# ============================================================================

# Growth stage taxonomy — the universal plant lifecycle
GROWTH_STAGES = {
    "seed_dormant": {
        "name": "Seed / Dormancy",
        "description": "Contained potential — seed coat enclosing embryo, or perennial rootstock dormant beneath soil. All structure latent.",
        "phenology_phase": "pre-emergence",
        "duration": "weeks to years (some seeds viable for centuries)",
        "visual_markers": [
            "seed coat texture — smooth, ridged, winged, or hairy",
            "soil surface showing no above-ground growth",
            "dormant bud scales tight and resinous on woody stems",
            "dry seed heads persisting from previous season",
            "underground bulb or rhizome cross-section showing stored energy"
        ],
        "color_palette": ["earth brown", "seed-coat tan", "dormant grey-brown", "soil black", "dry straw"],
        "structural_character": "compact, protected, minimal surface area, maximum density"
    },
    "germination": {
        "name": "Germination / Emergence",
        "description": "First breach — radicle extending down, hypocotyl arching up through soil. The moment of commitment from stored energy to active growth.",
        "phenology_phase": "emergence",
        "duration": "days to weeks",
        "visual_markers": [
            "radicle root tip emerging from split seed coat",
            "hypocotyl arch pushing through soil crust",
            "cotyledon leaves still folded, pale yellow-green",
            "soil surface cracking around emerging shoot",
            "fine root hairs visible on primary root"
        ],
        "color_palette": ["pale yellow-green", "white root", "split brown seed coat", "damp earth", "translucent pale"],
        "structural_character": "fragile, transitional, vertical thrust against gravity"
    },
    "seedling": {
        "name": "Seedling / Juvenile",
        "description": "First true leaves — cotyledons expanding, then replaced by juvenile foliage. Rapid vertical growth, thin stems, vulnerable.",
        "phenology_phase": "vegetative_early",
        "duration": "weeks to months",
        "visual_markers": [
            "cotyledon pair spreading flat — simple rounded shapes",
            "first true leaves emerging with species-characteristic form",
            "thin herbaceous stem with visible translucency",
            "root system shallow and spreading in topsoil",
            "proportionally large leaves relative to stem diameter"
        ],
        "color_palette": ["bright lime green", "translucent yellow-green", "thin green stem", "pale veins", "fresh emerald"],
        "structural_character": "delicate, disproportionate, rapid elongation, phototropic lean"
    },
    "vegetative_growth": {
        "name": "Vegetative Growth / Establishment",
        "description": "Leafy expansion — stem thickening, branching architecture developing, root system establishing. Energy capture maximized.",
        "phenology_phase": "vegetative_active",
        "duration": "months to years",
        "visual_markers": [
            "branching pattern establishing species-characteristic architecture",
            "leaf canopy filling available light space",
            "stem lignifying from base upward — green to brown gradient",
            "adventitious roots or tillers multiplying ground coverage",
            "internode spacing reflecting light competition"
        ],
        "color_palette": ["deep green", "forest green", "brown lignified stem", "light green new growth tips", "dark green mature leaf"],
        "structural_character": "expanding, branching, filling space, architectural framework building"
    },
    "tight_bud": {
        "name": "Bud Formation",
        "description": "Reproductive commitment — flower buds forming at growing points, swelling with compressed floral organs. Visible potential.",
        "phenology_phase": "reproductive_initiation",
        "duration": "days to weeks",
        "visual_markers": [
            "swollen bud tips at branch terminals or leaf axils",
            "bud scales separating to reveal colour beneath",
            "peduncle elongating to position bud above foliage",
            "bract leaves subtending flower clusters",
            "colour hint showing through translucent bud covering"
        ],
        "color_palette": ["green-pink bud", "swollen green", "hint of petal colour", "bract pale green", "red-tipped scales"],
        "structural_character": "compressed, swollen, poised, about to unfurl"
    },
    "full_bloom": {
        "name": "Full Bloom / Anthesis",
        "description": "Maximum floral display — petals fully expanded, stamens presenting pollen, nectaries active. Peak visual and biological spectacle.",
        "phenology_phase": "flowering",
        "duration": "days to weeks",
        "visual_markers": [
            "petals fully expanded displaying species-specific geometry",
            "stamens erect with visible pollen on anthers",
            "pistil receptive with glistening stigma surface",
            "nectary guides (UV patterns) visible in some species",
            "pollinators actively visiting — bees, butterflies, hummingbirds"
        ],
        "color_palette": ["species petal colour at peak saturation", "golden pollen", "green calyx", "white stamen filaments", "nectary deep colour"],
        "structural_character": "open, radial, maximally displayed, fragile perfection"
    },
    "fruit_heavy": {
        "name": "Fruiting / Seed Set",
        "description": "Petals fallen, fruit swelling — ovary developing into fruit/seed structure. Weight accumulating, branches bending.",
        "phenology_phase": "fruiting",
        "duration": "weeks to months",
        "visual_markers": [
            "swelling fruit/pod replacing withered flower parts",
            "green unripe fruit enlarging on persistent calyx",
            "branch architecture bending under increasing fruit weight",
            "colour change beginning as fruit approaches ripeness",
            "persistent dried petals and stamens attached to developing fruit"
        ],
        "color_palette": ["unripe green", "ripening blush", "dried petal brown", "swollen green-yellow", "mature fruit colour developing"],
        "structural_character": "weighted, pendant, swelling, gravitational pull visible"
    },
    "autumn_senescence": {
        "name": "Autumn Senescence / Colour Change",
        "description": "Chlorophyll withdrawal — green fading to reveal underlying pigments. Abscission layer forming. Controlled dismantling.",
        "phenology_phase": "senescence",
        "duration": "weeks",
        "visual_markers": [
            "chlorophyll retreating revealing carotenoid yellows and oranges",
            "anthocyanin production creating reds and purples in some species",
            "leaf margins browning before centers (acropetal senescence)",
            "abscission zone visible as colour band at leaf base",
            "mixed canopy — green, yellow, orange, red leaves on same tree"
        ],
        "color_palette": ["golden yellow", "burnt orange", "crimson red", "russet brown", "remaining green patches"],
        "structural_character": "releasing, thinning, colour saturated, transitional"
    },
    "winter_dormant": {
        "name": "Winter Dormancy / Bare Structure",
        "description": "Skeletal architecture — leaves dropped, bare branches revealing structural form. Dormant buds sealed. Energy stored below.",
        "phenology_phase": "dormancy",
        "duration": "months",
        "visual_markers": [
            "bare branch silhouette revealing species-characteristic architecture",
            "dormant buds sealed with resin or scales at twig tips",
            "bark texture and colour visible without leaf obstruction",
            "persistent fruit, seed heads, or leaf marcescence on some species",
            "frost, ice, or snow accumulation on branch architecture"
        ],
        "color_palette": ["bark brown", "grey branch", "bud scale dark", "sky visible through canopy", "frost white"],
        "structural_character": "skeletal, revealed, architectural, dormant strength"
    },
    "spring_flush": {
        "name": "Spring Flush / Bud Break",
        "description": "Explosive renewal — buds swelling and bursting, new leaves unfurling pale and translucent, sap rising. Maximum growth velocity.",
        "phenology_phase": "bud_break",
        "duration": "days to weeks",
        "visual_markers": [
            "buds swelling and splitting bud scales",
            "new leaves unfurling — pale, translucent, sometimes red-tinted",
            "catkins or early flowers appearing before or with leaves",
            "expanding leaf surface still crinkled from bud compression",
            "mixed stage canopy — old bark plus fresh pale growth"
        ],
        "color_palette": ["pale lime", "translucent yellow-green", "red-tinted new growth", "catkin yellow", "bud scale brown falling"],
        "structural_character": "bursting, unfurling, rapid expansion, tender and luminous"
    },
    "old_growth": {
        "name": "Old Growth / Mature Ecosystem",
        "description": "Maximum complexity — multi-layered canopy, epiphytes, understory, deadwood habitat, mycorrhizal networks. Centuries of accumulated structure.",
        "phenology_phase": "climax",
        "duration": "decades to millennia",
        "visual_markers": [
            "massive trunk diameter with deeply furrowed bark",
            "multi-layered canopy — emergent, canopy, understory, ground layer",
            "epiphytic ferns, mosses, orchids on branches and trunk",
            "standing dead wood (snags) with woodpecker cavities",
            "nurse logs on forest floor supporting new seedlings"
        ],
        "color_palette": ["deep forest green", "bark grey-brown", "moss bright green", "lichen grey-green", "dappled light gold"],
        "structural_character": "massive, layered, complex, self-sustaining ecosystem"
    },
    "bare_soil": {
        "name": "Bare Ground / Pioneer Stage",
        "description": "Pre-vegetation — exposed substrate awaiting colonization. Volcanic, glacial, cleared, or disturbed ground at ecological time-zero.",
        "phenology_phase": "pre-succession",
        "duration": "variable — disturbance-dependent",
        "visual_markers": [
            "exposed mineral soil or rock surface with no vegetation",
            "first pioneer species — lichens, mosses, annual weeds",
            "erosion rills where no root network stabilizes surface",
            "scattered organic debris if post-disturbance",
            "wind or water deposited seeds beginning to accumulate"
        ],
        "color_palette": ["mineral soil colours", "rock grey", "pioneer green specks", "erosion brown", "bare earth ochre"],
        "structural_character": "empty, exposed, potential-rich, substrate-dominant"
    },
}

# Plant form taxonomy
PLANT_FORMS = {
    "tree_deciduous": {
        "name": "Deciduous Tree",
        "examples": ["oak", "maple", "beech", "birch", "elm"],
        "growth_habit": "single trunk, branching crown, seasonal leaf cycle",
        "max_height": "10-40m",
        "lifespan": "decades to centuries",
        "characteristic_feature": "annual leaf display and winter architecture"
    },
    "tree_evergreen": {
        "name": "Evergreen Tree",
        "examples": ["pine", "spruce", "fir", "cedar", "holly"],
        "growth_habit": "conical to columnar, persistent foliage year-round",
        "max_height": "10-80m",
        "lifespan": "decades to millennia",
        "characteristic_feature": "persistent needle or broadleaf canopy"
    },
    "shrub": {
        "name": "Shrub",
        "examples": ["rose", "lilac", "hydrangea", "rhododendron", "hawthorn"],
        "growth_habit": "multi-stemmed, branching from base, dense form",
        "max_height": "1-6m",
        "lifespan": "years to decades",
        "characteristic_feature": "dense branching creating mass and volume"
    },
    "herbaceous_perennial": {
        "name": "Herbaceous Perennial",
        "examples": ["iris", "peony", "hosta", "delphinium", "echinacea"],
        "growth_habit": "dies back to ground annually, regrows from rootstock",
        "max_height": "0.3-2m",
        "lifespan": "years to decades (rootstock persists)",
        "characteristic_feature": "complete above-ground renewal each season"
    },
    "annual": {
        "name": "Annual",
        "examples": ["sunflower", "marigold", "wheat", "poppy", "basil"],
        "growth_habit": "complete lifecycle seed-to-seed in one season",
        "max_height": "0.1-3m",
        "lifespan": "months",
        "characteristic_feature": "rapid growth, prolific flowering, complete senescence"
    },
    "vine_climber": {
        "name": "Vine / Climber",
        "examples": ["wisteria", "clematis", "ivy", "grape", "morning glory"],
        "growth_habit": "elongated stems requiring support, tendrils or twining",
        "max_height": "2-30m (with support)",
        "lifespan": "annual to centuries (wisteria)",
        "characteristic_feature": "linear growth exploiting vertical structures"
    },
    "succulent": {
        "name": "Succulent / Xerophyte",
        "examples": ["cactus", "agave", "aloe", "sedum", "echeveria"],
        "growth_habit": "water-storing tissues, minimal leaf surface, slow growth",
        "max_height": "0.05-15m",
        "lifespan": "years to centuries",
        "characteristic_feature": "fleshy water-storing structures, drought adaptation"
    },
    "grass_graminoid": {
        "name": "Grass / Graminoid",
        "examples": ["wheat", "bamboo", "pampas grass", "fescue", "sedge"],
        "growth_habit": "linear leaves from basal meristem, tillering",
        "max_height": "0.05-25m (bamboo)",
        "lifespan": "annual to perennial",
        "characteristic_feature": "parallel venation, basal growth, wind pollinated"
    },
    "fern_moss": {
        "name": "Fern / Moss / Bryophyte",
        "examples": ["tree fern", "maidenhair fern", "sphagnum", "club moss"],
        "growth_habit": "spore reproduction, moisture-dependent, shade-tolerant",
        "max_height": "0.01-15m (tree ferns)",
        "lifespan": "years to decades",
        "characteristic_feature": "frond unfurling (fiddlehead), spore reproduction, ancient lineage"
    },
}

# Seasonal/biome context
BIOME_CONTEXTS = {
    "temperate_deciduous": {
        "description": "Four distinct seasons, broad-leaved forest, full autumn colour",
        "annual_pattern": "spring flush → summer canopy → autumn colour → winter bare",
        "light_quality": "varying angle and duration through year",
    },
    "tropical_rainforest": {
        "description": "Year-round warmth, high moisture, multi-layered canopy, no winter",
        "annual_pattern": "continuous growth with wet/dry seasonality in some regions",
        "light_quality": "high overhead, filtered through dense canopy layers",
    },
    "arid_desert": {
        "description": "Extreme drought, temperature swings, sparse vegetation, rare bloom events",
        "annual_pattern": "dormancy punctuated by rain-triggered mass flowering",
        "light_quality": "intense direct, minimal atmospheric filtering",
    },
    "boreal_taiga": {
        "description": "Long winters, short intense summers, coniferous dominance",
        "annual_pattern": "brief spring → explosive short summer → rapid autumn → long winter",
        "light_quality": "extreme seasonal variation, low winter angle, midnight sun summer",
    },
    "alpine_montane": {
        "description": "Wind exposure, UV intensity, compressed growing season, cushion plants",
        "annual_pattern": "snowmelt → rapid growth → brief bloom → early dormancy",
        "light_quality": "high UV, clear atmosphere, intense but short growing season",
    },
    "wetland_riparian": {
        "description": "Waterlogged soils, emergent vegetation, high biodiversity boundary",
        "annual_pattern": "water-level dependent cycles, reed and sedge dominance",
        "light_quality": "reflected from water surface, high humidity atmospheric scatter",
    },
}


# ============================================================================
# Phase 2.6/2.7 Parameter Space Definition
# ============================================================================

BOTANICAL_PARAMETER_NAMES = [
    "growth_stage",       # 0 = seed/dormant → 1 = old growth climax
    "vitality",           # 0 = stressed/dying → 1 = peak health/vigour
    "structural_complexity",  # 0 = simple/single → 1 = multi-layered ecosystem
    "reproductive_state", # 0 = purely vegetative → 1 = peak reproductive display
    "seasonal_position",  # 0 = deep winter → 1 = peak summer (circular, but linearized)
]

BOTANICAL_PARAMETER_BOUNDS = [0.0, 1.0]
BOTANICAL_DIMENSIONALITY = 5

# ============================================================================
# 10 Canonical Botanical States
# ============================================================================

BOTANICAL_CANONICAL_STATES: Dict[str, Dict[str, float]] = {
    "seed_dormant": {
        "growth_stage": 0.00, "vitality": 0.30, "structural_complexity": 0.05,
        "reproductive_state": 0.00, "seasonal_position": 0.10,
    },
    "germination": {
        "growth_stage": 0.10, "vitality": 0.65, "structural_complexity": 0.08,
        "reproductive_state": 0.00, "seasonal_position": 0.30,
    },
    "seedling": {
        "growth_stage": 0.20, "vitality": 0.75, "structural_complexity": 0.15,
        "reproductive_state": 0.00, "seasonal_position": 0.40,
    },
    "vegetative_growth": {
        "growth_stage": 0.40, "vitality": 0.85, "structural_complexity": 0.40,
        "reproductive_state": 0.10, "seasonal_position": 0.55,
    },
    "tight_bud": {
        "growth_stage": 0.50, "vitality": 0.80, "structural_complexity": 0.45,
        "reproductive_state": 0.50, "seasonal_position": 0.60,
    },
    "full_bloom": {
        "growth_stage": 0.55, "vitality": 0.90, "structural_complexity": 0.50,
        "reproductive_state": 1.00, "seasonal_position": 0.70,
    },
    "fruit_heavy": {
        "growth_stage": 0.60, "vitality": 0.70, "structural_complexity": 0.50,
        "reproductive_state": 0.75, "seasonal_position": 0.80,
    },
    "autumn_senescence": {
        "growth_stage": 0.55, "vitality": 0.40, "structural_complexity": 0.45,
        "reproductive_state": 0.20, "seasonal_position": 0.90,
    },
    "winter_dormant": {
        "growth_stage": 0.50, "vitality": 0.25, "structural_complexity": 0.35,
        "reproductive_state": 0.00, "seasonal_position": 0.00,
    },
    "spring_flush": {
        "growth_stage": 0.45, "vitality": 0.95, "structural_complexity": 0.38,
        "reproductive_state": 0.15, "seasonal_position": 0.25,
    },
    "old_growth": {
        "growth_stage": 1.00, "vitality": 0.70, "structural_complexity": 1.00,
        "reproductive_state": 0.40, "seasonal_position": 0.65,
    },
    "bare_soil": {
        "growth_stage": 0.00, "vitality": 0.05, "structural_complexity": 0.00,
        "reproductive_state": 0.00, "seasonal_position": 0.50,
    },
}


# ============================================================================
# 6 Visual Types
# ============================================================================

BOTANICAL_VISUAL_TYPES = {
    "dormant_minimal": {
        "center": {
            "growth_stage": 0.15, "vitality": 0.25, "structural_complexity": 0.10,
            "reproductive_state": 0.00, "seasonal_position": 0.10,
        },
        "keywords": [
            "bare skeletal branch architecture against open sky",
            "dormant bud scales sealed with resin at twig tips",
            "soil surface with scattered seed and dried organic matter",
            "winter light raking across bark texture and branch form",
            "contained potential — all growth latent beneath surface",
        ],
        "optical": {"finish": "matte_bark", "scatter": "silhouette_branch", "transparency": "bare_translucent"},
        "color_associations": ["bark brown", "dormant grey", "winter sky blue-white", "frost white", "seed-coat tan"],
    },
    "emergent_tender": {
        "center": {
            "growth_stage": 0.18, "vitality": 0.72, "structural_complexity": 0.12,
            "reproductive_state": 0.00, "seasonal_position": 0.35,
        },
        "keywords": [
            "pale translucent new growth catching backlight",
            "unfurling leaves still crinkled from bud compression",
            "thin green stems with visible internal vascular structure",
            "spring flush colour — lime, yellow-green, red-tinted new leaf",
            "soil surface cracking around emerging shoot force",
        ],
        "optical": {"finish": "translucent_waxy", "scatter": "backlit_glow", "transparency": "juvenile_translucent"},
        "color_associations": ["pale lime", "translucent yellow-green", "red new growth", "spring green", "damp earth"],
    },
    "lush_canopy": {
        "center": {
            "growth_stage": 0.50, "vitality": 0.85, "structural_complexity": 0.48,
            "reproductive_state": 0.15, "seasonal_position": 0.60,
        },
        "keywords": [
            "dense leaf canopy creating layered light filtration",
            "deep green mature foliage with waxy cuticle surface",
            "branching architecture established and space-filling",
            "dappled light pattern on forest floor beneath canopy",
            "multiple growth stages visible — old wood supporting new leaves",
        ],
        "optical": {"finish": "waxy_cuticle", "scatter": "dappled_filtered", "transparency": "canopy_layered"},
        "color_associations": ["deep forest green", "dark green shadow", "bright green sun-leaf", "bark brown", "dappled gold"],
    },
    "floral_display": {
        "center": {
            "growth_stage": 0.55, "vitality": 0.88, "structural_complexity": 0.50,
            "reproductive_state": 0.90, "seasonal_position": 0.68,
        },
        "keywords": [
            "petals fully expanded in species-specific geometric array",
            "pollen visible as golden dust on anther surfaces",
            "colour contrast between floral display and green foliage",
            "reproductive structures arranged for pollinator access",
            "peak biological spectacle — maximum colour and form investment",
        ],
        "optical": {"finish": "petal_velvet", "scatter": "pollen_shimmer", "transparency": "petal_translucent"},
        "color_associations": ["petal colour at peak saturation", "golden pollen", "green calyx", "stamen white", "nectary deep"],
    },
    "senescent_rich": {
        "center": {
            "growth_stage": 0.55, "vitality": 0.38, "structural_complexity": 0.45,
            "reproductive_state": 0.30, "seasonal_position": 0.88,
        },
        "keywords": [
            "autumn pigment reveal — carotenoid yellows, anthocyanin reds",
            "chlorophyll withdrawal creating mixed green-yellow-red canopy",
            "fruit and seed structures ripened and pendant on branches",
            "leaf margins browning in acropetal senescence pattern",
            "controlled dismantling — beauty in the process of release",
        ],
        "optical": {"finish": "dry_matte", "scatter": "warm_scatter", "transparency": "thinning_canopy"},
        "color_associations": ["golden yellow", "burnt orange", "crimson red", "russet brown", "persistent green"],
    },
    "ecosystem_complex": {
        "center": {
            "growth_stage": 0.90, "vitality": 0.68, "structural_complexity": 0.92,
            "reproductive_state": 0.35, "seasonal_position": 0.60,
        },
        "keywords": [
            "massive trunk with deeply furrowed bark supporting epiphytes",
            "multi-layered canopy — emergent, canopy, understory, ground cover",
            "nurse logs on forest floor with seedlings growing from decay",
            "moss and lichen covering every available surface",
            "centuries of accumulated structure creating habitat complexity",
        ],
        "optical": {"finish": "bark_rough", "scatter": "deep_layer_filter", "transparency": "multi_layer_dapple"},
        "color_associations": ["deep green layers", "bark grey", "moss bright green", "lichen silver-green", "decay brown"],
    },
}


# ============================================================================
# Visual Vocabulary
# ============================================================================

BOTANICAL_VISUAL_VOCABULARY = {
    "growth_energy": [
        "no visible growth activity — dormant or pre-emergence",
        "first signs of emergence — cracking soil, swelling buds",
        "active early growth — rapid elongation, pale new tissue",
        "established growth — branching, leaf expansion, thickening",
        "vigorous mature growth — full canopy, dense foliage",
        "peak growth complexity — multi-layered, self-shading",
        "climax community — maximum structural complexity achieved",
        "old growth stability — slow growth, massive accumulated structure",
    ],
    "color_season": [
        "winter palette — grey bark, brown leaf litter, white frost",
        "late winter — faint green hint beneath bud scales",
        "early spring — pale lime new growth against dark branches",
        "spring peak — vivid fresh greens and blossom colour",
        "early summer — deep green canopy established",
        "late summer — heavy mature green, slight dusty quality",
        "autumn — yellow, orange, red pigment reveal through canopy",
        "late autumn — russet, brown, bare branches appearing through thinning canopy",
    ],
    "reproductive_display": [
        "purely vegetative — no reproductive structures visible",
        "early bud formation — swollen growing points",
        "bud ready — flower buds distinct, colour showing through",
        "early bloom — first flowers opening",
        "full bloom — maximum floral display, peak colour",
        "late bloom — petals beginning to fall, fruit forming",
        "fruit and seed — pods swelling, colour changing toward ripeness",
        "seed dispersal — dry structures releasing, wind-catching forms",
    ],
    "structural_form": [
        "bare substrate — no plant structure present",
        "minimal — single stem, few leaves, ground-hugging",
        "simple — single growth form, basic branching",
        "developing — branching pattern establishing, canopy forming",
        "established — characteristic species architecture visible",
        "complex — multiple growth layers, varied age classes",
        "highly complex — epiphytes, understory, canopy, emergent layers",
        "maximum complexity — ancient structure with full ecosystem dependents",
    ],
    "light_interaction": [
        "open exposure — no canopy filtration, full direct light",
        "minimal filtering — sparse foliage, mostly transparent",
        "light dappling — scattered leaf shadows creating pattern",
        "moderate filtering — canopy reducing light to 40-60%",
        "heavy filtering — dense canopy creating deep shade",
        "layered filtration — light passing through multiple canopy layers",
        "cathedral light — rare shafts penetrating dense canopy",
        "understory adaptation — diffuse green-filtered light only",
    ],
    "surface_texture": [
        "smooth seed coat or bare mineral surface",
        "soft tender tissue — cotyledon, new leaf, petal",
        "herbaceous — flexible green stems, thin leaf blades",
        "semi-woody — partially lignified, bark beginning to form",
        "woody — established bark with species-characteristic texture",
        "deeply textured — furrowed bark, lichen colonies, rough surface",
        "complex layered — bark, moss, epiphyte creating composite surface",
        "ancient weathered — massive fissured bark, centuries of character",
    ],
}


# ============================================================================
# Phase 2.6 Rhythmic Presets
# ============================================================================

BOTANICAL_RHYTHMIC_PRESETS = {
    "seasonal_cycle": {
        "period": 16,
        "state_a": "winter_dormant",
        "state_b": "vegetative_growth",
        "pattern": "sinusoidal",
        "description": (
            "Full winter-to-summer arc — bare dormancy warming into "
            "peak vegetative growth and back. The annual pulse of "
            "deciduous landscapes. Shared period 16 with patina/grading."
        ),
    },
    "bloom_pulse": {
        "period": 22,
        "state_a": "tight_bud",
        "state_b": "full_bloom",
        "pattern": "sinusoidal",
        "description": (
            "Compressed bud swelling into full floral display — "
            "the reproductive climax and retreat. "
            "Shared period 22 with catastrophe/heraldic/splash/grading."
        ),
    },
    "succession_wave": {
        "period": 30,
        "state_a": "bare_soil",
        "state_b": "old_growth",
        "pattern": "sinusoidal",
        "description": (
            "Bare ground building toward climax forest — the full "
            "ecological succession arc from pioneer to old growth. "
            "MAJOR LCM HUB period 30 for full-system synchronization."
        ),
    },
    "deciduous_breathing": {
        "period": 18,
        "state_a": "autumn_senescence",
        "state_b": "spring_flush",
        "pattern": "sinusoidal",
        "description": (
            "Autumn dismantling reversing into spring renewal — "
            "the leaf cycle oscillation between release and rebirth. "
            "Shared period 18 with nuclear/splash/patina/grading."
        ),
    },
    "fruit_pendulum": {
        "period": 24,
        "state_a": "full_bloom",
        "state_b": "fruit_heavy",
        "pattern": "sinusoidal",
        "description": (
            "Peak bloom transitioning into heavy fruit — the reproductive "
            "arc from pollination display to seed investment. "
            "Shared period 24 with patina/grading."
        ),
    },
}


# ============================================================================
# Phase 2.7 Attractor Presets
# ============================================================================

BOTANICAL_ATTRACTOR_PRESETS = {
    "period_30": {
        "name": "Period 30 — Universal Sync",
        "description": (
            "Dominant LCM synchronization. Botanical succession_wave preset "
            "(period 30) locks directly. State is mid-succession established "
            "woodland — complex enough for dappled light, young enough for "
            "vigorous growth. The most stable multi-domain botanical state."
        ),
        "basin_size": 0.116, "classification": "lcm_sync",
        "source_domains": ["microscopy", "diatom", "heraldic", "surface_design", "splash", "patina", "grading", "botanical"],
        "state": {
            "growth_stage": 0.55, "vitality": 0.75, "structural_complexity": 0.55,
            "reproductive_state": 0.30, "seasonal_position": 0.55,
        },
    },
    "period_29": {
        "name": "Period 29 — Emergent Resonance",
        "description": (
            "Emergent multi-domain attractor. Botanical character is an "
            "established garden in late spring — past flush, approaching bloom, "
            "with layered structure and building reproductive energy. "
            "This composite state exists in no single canonical stage."
        ),
        "basin_size": 0.084, "classification": "lcm_sync",
        "source_domains": ["microscopy", "nuclear", "catastrophe", "diatom", "heraldic"],
        "state": {
            "growth_stage": 0.48, "vitality": 0.82, "structural_complexity": 0.42,
            "reproductive_state": 0.40, "seasonal_position": 0.50,
        },
    },
    "period_19": {
        "name": "Period 19 — Gap Flow",
        "description": (
            "Novel gap-filler. Botanical state is the exact moment of bud "
            "break — compressed structure about to release into rapid expansion. "
            "Maximum stored potential energy at the threshold of deployment."
        ),
        "basin_size": 0.074, "classification": "novel",
        "source_domains": ["microscopy", "nuclear", "catastrophe", "diatom"],
        "state": {
            "growth_stage": 0.38, "vitality": 0.90, "structural_complexity": 0.30,
            "reproductive_state": 0.10, "seasonal_position": 0.28,
        },
    },
    "period_28": {
        "name": "Period 28 — Composite Beat",
        "description": (
            "Novel composite beat. Botanical tension between peak bloom and "
            "beginning senescence — flowers still open while first fruits set "
            "and earliest leaves begin to turn. The held breath of late summer."
        ),
        "basin_size": 0.024, "classification": "novel",
        "source_domains": ["microscopy", "nuclear", "catastrophe", "diatom"],
        "state": {
            "growth_stage": 0.58, "vitality": 0.62, "structural_complexity": 0.50,
            "reproductive_state": 0.65, "seasonal_position": 0.78,
        },
    },
    "period_60": {
        "name": "Period 60 — Harmonic Hub",
        "description": (
            "Major LCM hub. Full botanical year plays out — every growth "
            "stage and season gets representation in the long cycle. "
            "Complex synchronization for advanced multi-domain work."
        ),
        "basin_size": 0.040, "classification": "harmonic",
        "source_domains": ["microscopy", "nuclear", "catastrophe", "diatom"],
        "state": {
            "growth_stage": 0.50, "vitality": 0.65, "structural_complexity": 0.45,
            "reproductive_state": 0.35, "seasonal_position": 0.50,
        },
    },
    "bifurcation_edge": {
        "name": "Bifurcation Edge — Bloom Threshold",
        "description": (
            "Curated state at the exact threshold between vegetative "
            "growth and reproductive commitment. Buds forming but not "
            "yet opened — the plant's decision point between more leaves "
            "or flowers. Maximum developmental ambiguity."
        ),
        "basin_size": None, "classification": "curated",
        "source_domains": ["botanical"],
        "state": {
            "growth_stage": 0.48, "vitality": 0.82, "structural_complexity": 0.44,
            "reproductive_state": 0.45, "seasonal_position": 0.58,
        },
    },
    "organic_complexity": {
        "name": "Organic Complexity — Cathedral Forest",
        "description": (
            "Curated state at maximum ecological complexity. Ancient "
            "old-growth forest with full multi-layered canopy, epiphytes, "
            "nurse logs, and cathedral light shafts. The botanical "
            "equivalent of wabi-sabi — centuries of accumulated life."
        ),
        "basin_size": None, "classification": "curated",
        "source_domains": ["botanical"],
        "state": {
            "growth_stage": 0.95, "vitality": 0.72, "structural_complexity": 0.95,
            "reproductive_state": 0.35, "seasonal_position": 0.60,
        },
    },
}


# ============================================================================
# Helper Functions
# ============================================================================

def _bot_dist(a: Dict[str, float], b: Dict[str, float]) -> float:
    return math.sqrt(sum((a[p] - b[p]) ** 2 for p in BOTANICAL_PARAMETER_NAMES))

def _bot_nearest_canonical(state: Dict[str, float]) -> tuple:
    best_id, best_d = None, float("inf")
    for sid, c in BOTANICAL_CANONICAL_STATES.items():
        d = _bot_dist(state, c)
        if d < best_d: best_id, best_d = sid, d
    return best_id, best_d

def _bot_nearest_visual(state: Dict[str, float]) -> tuple:
    best_id, best_d = None, float("inf")
    for vid, vd in BOTANICAL_VISUAL_TYPES.items():
        d = _bot_dist(state, vd["center"])
        if d < best_d: best_id, best_d = vid, d
    return best_id, best_d

def _bot_interp(a: Dict[str, float], b: Dict[str, float], t: float, pattern: str = "sinusoidal") -> Dict[str, float]:
    if pattern == "sinusoidal": alpha = 0.5 * (1.0 - math.cos(math.pi * t))
    elif pattern == "triangular": alpha = 2.0 * t if t <= 0.5 else 2.0 * (1.0 - t)
    elif pattern == "square": alpha = 0.0 if t < 0.5 else 1.0
    else: alpha = t
    return {p: a[p] + alpha * (b[p] - a[p]) for p in BOTANICAL_PARAMETER_NAMES}

def _bot_select_vocab(state: Dict[str, float]) -> Dict[str, List[str]]:
    selected = {}
    for cat, terms in BOTANICAL_VISUAL_VOCABULARY.items():
        if cat == "growth_energy": idx = round(state["growth_stage"] * (len(terms) - 1))
        elif cat == "color_season": idx = round(state["seasonal_position"] * (len(terms) - 1))
        elif cat == "reproductive_display": idx = round(state["reproductive_state"] * (len(terms) - 1))
        elif cat == "structural_form": idx = round(state["structural_complexity"] * (len(terms) - 1))
        elif cat == "light_interaction": idx = round(state["structural_complexity"] * (len(terms) - 1))
        elif cat == "surface_texture":
            v = (state["growth_stage"] * 0.6 + state["structural_complexity"] * 0.4)
            idx = round(v * (len(terms) - 1))
        else: idx = 0
        idx = max(0, min(idx, len(terms) - 1))
        neighbors = [terms[max(0, idx - 1)], terms[idx], terms[min(len(terms) - 1, idx + 1)]]
        selected[cat] = list(dict.fromkeys(neighbors))
    return selected

def _bot_extract_keywords(text: str) -> Dict[str, List[str]]:
    tl = text.lower()
    matches = {"stages": [], "forms": [], "seasons": [], "biomes": []}
    stage_pats = {
        "seed_dormant": ["seed", "dormant", "bulb", "tuber"],
        "germination": ["germinate", "sprouting", "emerging", "seedling emerging"],
        "seedling": ["seedling", "sapling", "young plant", "juvenile"],
        "vegetative_growth": ["growing", "leafy", "vegetative", "foliage"],
        "tight_bud": ["bud", "budding", "about to bloom"],
        "full_bloom": ["bloom", "flower", "blossom", "flowering", "in flower"],
        "fruit_heavy": ["fruit", "berry", "seed pod", "harvest", "ripe"],
        "autumn_senescence": ["autumn", "fall colour", "turning", "senescence", "fall foliage"],
        "winter_dormant": ["winter", "bare", "dormant", "leafless", "skeletal"],
        "spring_flush": ["spring", "bud break", "new growth", "fresh leaves", "unfurling"],
        "old_growth": ["old growth", "ancient", "forest", "cathedral", "climax"],
        "bare_soil": ["bare", "cleared", "pioneer", "disturbed"],
    }
    for st, pats in stage_pats.items():
        for p in pats:
            if p in tl: matches["stages"].append(st); break
    form_pats = {
        "tree_deciduous": ["oak", "maple", "beech", "deciduous tree", "birch"],
        "tree_evergreen": ["pine", "spruce", "fir", "evergreen", "conifer", "cedar"],
        "shrub": ["shrub", "bush", "hedge", "rose bush"],
        "herbaceous_perennial": ["perennial", "iris", "peony", "hosta"],
        "annual": ["annual", "sunflower", "marigold", "poppy", "wheat"],
        "vine_climber": ["vine", "wisteria", "clematis", "ivy", "climbing"],
        "succulent": ["cactus", "succulent", "agave", "aloe"],
        "grass_graminoid": ["grass", "bamboo", "meadow", "prairie", "wheat field"],
        "fern_moss": ["fern", "moss", "fiddlehead", "bryophyte"],
    }
    for fm, pats in form_pats.items():
        for p in pats:
            if p in tl: matches["forms"].append(fm); break
    season_pats = {"spring": ["spring"], "summer": ["summer"], "autumn": ["autumn", "fall"], "winter": ["winter"]}
    for se, pats in season_pats.items():
        for p in pats:
            if p in tl: matches["seasons"].append(se); break
    return matches


# ============================================================================
# LAYER 1 TOOLS
# ============================================================================

@mcp.tool()
def list_growth_stages() -> str:
    """List all 12 growth stages with phenology phase and visual markers. Layer 1 (0 tokens)."""
    result = {}
    for sid, sd in GROWTH_STAGES.items():
        result[sid] = {"name": sd["name"], "description": sd["description"],
                       "phenology_phase": sd["phenology_phase"], "duration": sd["duration"]}
    return json.dumps({"growth_stages": result, "total_stages": len(result)}, indent=2)

@mcp.tool()
def get_growth_stage_details(stage_id: str) -> str:
    """Get complete specification for a growth stage. Layer 1 (0 tokens)."""
    if stage_id not in GROWTH_STAGES:
        return json.dumps({"error": f"Unknown: {stage_id}", "available": list(GROWTH_STAGES.keys())})
    return json.dumps(GROWTH_STAGES[stage_id], indent=2)

@mcp.tool()
def list_plant_forms() -> str:
    """List all 9 plant form categories. Layer 1 (0 tokens)."""
    result = {}
    for fid, fd in PLANT_FORMS.items():
        result[fid] = {"name": fd["name"], "examples": fd["examples"],
                       "growth_habit": fd["growth_habit"], "characteristic_feature": fd["characteristic_feature"]}
    return json.dumps({"plant_forms": result, "total_forms": len(result)}, indent=2)

@mcp.tool()
def get_plant_form_details(form_id: str) -> str:
    """Get complete specification for a plant form. Layer 1 (0 tokens)."""
    if form_id not in PLANT_FORMS:
        return json.dumps({"error": f"Unknown: {form_id}", "available": list(PLANT_FORMS.keys())})
    return json.dumps(PLANT_FORMS[form_id], indent=2)

@mcp.tool()
def list_biome_contexts() -> str:
    """List all 6 biome contexts with seasonal patterns. Layer 1 (0 tokens)."""
    return json.dumps({"biome_contexts": BIOME_CONTEXTS, "total_biomes": len(BIOME_CONTEXTS)}, indent=2)


# ============================================================================
# LAYER 2 TOOLS
# ============================================================================

@mcp.tool()
def classify_botanical_intent(user_intent: str) -> str:
    """Classify botanical intent from user description. Layer 2 (0 tokens)."""
    matches = _bot_extract_keywords(user_intent)
    primary_stage = matches["stages"][0] if matches["stages"] else "vegetative_growth"
    primary_form = matches["forms"][0] if matches["forms"] else "tree_deciduous"
    total = sum(len(v) for v in matches.values())
    confidence = min(total / 4.0, 1.0)
    return json.dumps({
        "primary_stage": primary_stage,
        "stage_details": {"name": GROWTH_STAGES[primary_stage]["name"],
                          "phenology_phase": GROWTH_STAGES[primary_stage]["phenology_phase"]},
        "primary_form": primary_form,
        "form_details": {"name": PLANT_FORMS[primary_form]["name"]},
        "detected_seasons": matches["seasons"],
        "confidence": round(max(confidence, 0.3), 2),
        "matched_keywords": matches,
    }, indent=2)

@mcp.tool()
def map_botanical_parameters(
    stage_id: str, plant_form: str = "tree_deciduous",
    intensity: str = "moderate", emphasis: str = "balanced",
) -> str:
    """Map botanical specification to visual parameters. Layer 2 (0 tokens)."""
    if stage_id not in GROWTH_STAGES:
        return json.dumps({"error": f"Unknown: {stage_id}", "available": list(GROWTH_STAGES.keys())})
    stage = GROWTH_STAGES[stage_id]
    form = PLANT_FORMS.get(plant_form, PLANT_FORMS["tree_deciduous"])
    state = BOTANICAL_CANONICAL_STATES.get(stage_id, BOTANICAL_CANONICAL_STATES["vegetative_growth"])
    vtype, vdist = _bot_nearest_visual(state)
    vdata = BOTANICAL_VISUAL_TYPES[vtype]
    vocab = _bot_select_vocab(state)
    return json.dumps({
        "stage_id": stage_id, "stage_name": stage["name"], "plant_form": plant_form,
        "form_name": form["name"], "intensity": intensity, "emphasis": emphasis,
        "state": state, "nearest_visual_type": vtype, "visual_distance": round(vdist, 4),
        "visual_markers": stage["visual_markers"], "color_palette": stage["color_palette"],
        "structural_character": stage["structural_character"],
        "optical_properties": vdata["optical"], "keywords": vdata["keywords"],
        "color_associations": vdata["color_associations"], "full_vocabulary": vocab,
    }, indent=2)


# ============================================================================
# LAYER 3
# ============================================================================

@mcp.tool()
def enhance_botanical_prompt(
    user_intent: str, stage_override: Optional[str] = None,
    plant_form: Optional[str] = None, intensity: str = "moderate",
) -> str:
    """Prepare complete botanical enhancement for Claude synthesis. Layer 3 interface."""
    classification = json.loads(classify_botanical_intent(user_intent))
    stage_id = stage_override or classification["primary_stage"]
    form_id = plant_form or classification["primary_form"]
    params = json.loads(map_botanical_parameters(stage_id=stage_id, plant_form=form_id, intensity=intensity))
    return json.dumps({
        "original_intent": user_intent, "intensity": intensity,
        "classification": classification, "botanical_specification": params,
        "synthesis_instructions": {
            "task": "Synthesize image prompt from botanical growth parameters",
            "guidelines": [
                "Use visual_markers for phenologically accurate detail",
                "Reference color_palette for stage-appropriate colouring",
                "Translate structural_character into spatial composition",
                "Name specific plant structures — petiole, anther, cambium, not just 'plant parts'",
                "Describe light interaction with leaf surfaces — translucency, dappling, cuticle gloss",
                "Maintain biological accuracy — correct stage progression for the plant form",
            ],
        },
    }, indent=2)


# ============================================================================
# PHASE 2.6 TOOLS
# ============================================================================

@mcp.tool()
def get_botanical_canonical_states() -> str:
    """List all 12 canonical botanical states with 5D coordinates. Layer 1 (0 tokens)."""
    result = {}
    for sid, coords in BOTANICAL_CANONICAL_STATES.items():
        vtype, vdist = _bot_nearest_visual(coords)
        result[sid] = {"coordinates": coords, "nearest_visual_type": vtype, "visual_distance": round(vdist, 4)}
    return json.dumps({"canonical_states": result, "parameter_names": BOTANICAL_PARAMETER_NAMES,
                       "dimensionality": BOTANICAL_DIMENSIONALITY, "total_states": len(result)}, indent=2)

@mcp.tool()
def get_botanical_visual_types() -> str:
    """List all 6 botanical visual types with keywords and optical properties. Layer 1 (0 tokens)."""
    result = {}
    for vid, vd in BOTANICAL_VISUAL_TYPES.items():
        result[vid] = {"center": vd["center"], "keywords": vd["keywords"],
                       "optical": vd["optical"], "color_associations": vd["color_associations"]}
    return json.dumps({"visual_types": result, "total_types": len(result),
                       "parameter_names": BOTANICAL_PARAMETER_NAMES}, indent=2)

@mcp.tool()
def list_botanical_rhythmic_presets() -> str:
    """List all 5 Phase 2.6 rhythmic presets for botanical aesthetics. Layer 2 (0 tokens)."""
    result = {}
    for name, cfg in BOTANICAL_RHYTHMIC_PRESETS.items():
        result[name] = {"period": cfg["period"], "state_a": cfg["state_a"], "state_b": cfg["state_b"],
                        "pattern": cfg["pattern"], "description": cfg["description"]}
    return json.dumps({"presets": result, "total_presets": len(result),
                       "periods": sorted(set(c["period"] for c in BOTANICAL_RHYTHMIC_PRESETS.values()))}, indent=2)

@mcp.tool()
def apply_botanical_rhythmic_preset(preset_name: str) -> str:
    """Apply a curated botanical rhythmic preset. Layer 2 (0 tokens)."""
    if preset_name not in BOTANICAL_RHYTHMIC_PRESETS:
        return json.dumps({"error": f"Unknown: {preset_name}", "available": list(BOTANICAL_RHYTHMIC_PRESETS.keys())})
    cfg = BOTANICAL_RHYTHMIC_PRESETS[preset_name]
    sa = BOTANICAL_CANONICAL_STATES[cfg["state_a"]]
    sb = BOTANICAL_CANONICAL_STATES[cfg["state_b"]]
    period = cfg["period"]
    seq = []
    for step in range(period):
        t = step / period
        state = _bot_interp(sa, sb, t, cfg["pattern"])
        vt, vd = _bot_nearest_visual(state)
        seq.append({"step": step, "phase": round(t, 4),
                     "state": {k: round(v, 4) for k, v in state.items()},
                     "nearest_visual_type": vt, "visual_distance": round(vd, 4)})
    return json.dumps({"preset": preset_name, "period": period, "pattern": cfg["pattern"],
                       "state_a": cfg["state_a"], "state_b": cfg["state_b"],
                       "description": cfg["description"], "sequence": seq, "total_steps": len(seq)}, indent=2)

@mcp.tool()
def generate_botanical_rhythmic_sequence(
    state_a_id: str, state_b_id: str, oscillation_pattern: str = "sinusoidal",
    num_cycles: int = 3, steps_per_cycle: int = 20, phase_offset: float = 0.0,
) -> str:
    """Generate custom rhythmic oscillation between any two botanical states. Layer 2 (0 tokens)."""
    if state_a_id not in BOTANICAL_CANONICAL_STATES:
        return json.dumps({"error": f"Unknown: {state_a_id}", "available": list(BOTANICAL_CANONICAL_STATES.keys())})
    if state_b_id not in BOTANICAL_CANONICAL_STATES:
        return json.dumps({"error": f"Unknown: {state_b_id}", "available": list(BOTANICAL_CANONICAL_STATES.keys())})
    sa = BOTANICAL_CANONICAL_STATES[state_a_id]
    sb = BOTANICAL_CANONICAL_STATES[state_b_id]
    total = num_cycles * steps_per_cycle
    seq = []
    for step in range(total):
        t = (step / steps_per_cycle + phase_offset) % 1.0
        state = _bot_interp(sa, sb, t, oscillation_pattern)
        vt, vd = _bot_nearest_visual(state)
        seq.append({"step": step, "cycle": step // steps_per_cycle, "phase": round(t, 4),
                     "state": {k: round(v, 4) for k, v in state.items()},
                     "nearest_visual_type": vt, "visual_distance": round(vd, 4)})
    return json.dumps({"state_a": state_a_id, "state_b": state_b_id, "pattern": oscillation_pattern,
                       "num_cycles": num_cycles, "steps_per_cycle": steps_per_cycle,
                       "phase_offset": phase_offset, "total_steps": total, "sequence": seq}, indent=2)

@mcp.tool()
def compute_botanical_distance(id_1: str, id_2: str) -> str:
    """Compute distance between two botanical states. Layer 2 (0 tokens)."""
    if id_1 not in BOTANICAL_CANONICAL_STATES:
        return json.dumps({"error": f"Unknown: {id_1}", "available": list(BOTANICAL_CANONICAL_STATES.keys())})
    if id_2 not in BOTANICAL_CANONICAL_STATES:
        return json.dumps({"error": f"Unknown: {id_2}", "available": list(BOTANICAL_CANONICAL_STATES.keys())})
    a = BOTANICAL_CANONICAL_STATES[id_1]; b = BOTANICAL_CANONICAL_STATES[id_2]
    diffs = {p: round(b[p] - a[p], 4) for p in BOTANICAL_PARAMETER_NAMES}
    return json.dumps({"id_1": id_1, "id_2": id_2, "euclidean_distance": round(_bot_dist(a, b), 4),
                       "per_parameter_diff": diffs, "dominant_axis": max(diffs, key=lambda p: abs(diffs[p]))}, indent=2)

@mcp.tool()
def compute_botanical_trajectory(start_id: str, end_id: str, num_steps: int = 20) -> str:
    """Compute smooth trajectory between two botanical states. Layer 2 (0 tokens)."""
    if start_id not in BOTANICAL_CANONICAL_STATES:
        return json.dumps({"error": f"Unknown: {start_id}", "available": list(BOTANICAL_CANONICAL_STATES.keys())})
    if end_id not in BOTANICAL_CANONICAL_STATES:
        return json.dumps({"error": f"Unknown: {end_id}", "available": list(BOTANICAL_CANONICAL_STATES.keys())})
    a = BOTANICAL_CANONICAL_STATES[start_id]; b = BOTANICAL_CANONICAL_STATES[end_id]
    traj = []
    for i in range(num_steps + 1):
        t = i / num_steps
        state = {p: round(a[p] + t * (b[p] - a[p]), 4) for p in BOTANICAL_PARAMETER_NAMES}
        vt, vd = _bot_nearest_visual(state)
        nc, cd = _bot_nearest_canonical(state)
        traj.append({"step": i, "t": round(t, 4), "state": state, "nearest_visual_type": vt,
                      "visual_distance": round(vd, 4), "nearest_canonical": nc, "canonical_distance": round(cd, 4)})
    return json.dumps({"start": start_id, "end": end_id, "total_distance": round(_bot_dist(a, b), 4),
                       "num_steps": num_steps, "trajectory": traj}, indent=2)

@mcp.tool()
def extract_botanical_visual_vocabulary(
    state: Optional[Dict[str, float]] = None, botanical_id: Optional[str] = None, strength: float = 1.0,
) -> str:
    """Extract visual vocabulary from botanical parameter coordinates. Layer 2 (0 tokens)."""
    if state is None and botanical_id is None:
        return json.dumps({"error": "Provide either state or botanical_id"})
    if botanical_id is not None:
        if botanical_id not in BOTANICAL_CANONICAL_STATES:
            return json.dumps({"error": f"Unknown: {botanical_id}", "available": list(BOTANICAL_CANONICAL_STATES.keys())})
        state = BOTANICAL_CANONICAL_STATES[botanical_id]
    for p in BOTANICAL_PARAMETER_NAMES:
        if p not in state:
            return json.dumps({"error": f"Missing: {p}", "required": BOTANICAL_PARAMETER_NAMES})
    vt, vd = _bot_nearest_visual(state)
    vdata = BOTANICAL_VISUAL_TYPES[vt]
    vocab = _bot_select_vocab(state)
    nc, cd = _bot_nearest_canonical(state)
    return json.dumps({
        "nearest_visual_type": vt, "distance": round(vd, 4),
        "keywords": vdata["keywords"], "optical_properties": vdata["optical"],
        "color_associations": vdata["color_associations"],
        "nearest_canonical_state": nc, "canonical_distance": round(cd, 4),
        "vocabulary_by_category": vocab, "strength": strength,
        "input_state": {k: round(v, 4) for k, v in state.items()},
    }, indent=2)


# ============================================================================
# PHASE 2.7 TOOLS
# ============================================================================

@mcp.tool()
def list_botanical_attractor_presets() -> str:
    """List all 7 attractor presets for botanical visualization. Layer 2 (0 tokens)."""
    result = {}
    for aid, ad in BOTANICAL_ATTRACTOR_PRESETS.items():
        vt, vd = _bot_nearest_visual(ad["state"])
        result[aid] = {"name": ad["name"], "description": ad["description"],
                       "basin_size": ad["basin_size"], "classification": ad["classification"],
                       "source_domains": ad["source_domains"], "state": ad["state"],
                       "nearest_visual_type": vt, "visual_distance": round(vd, 4)}
    return json.dumps({"attractor_presets": result, "total_presets": len(result),
                       "parameter_names": BOTANICAL_PARAMETER_NAMES}, indent=2)

@mcp.tool()
def generate_botanical_attractor_prompt(
    attractor_id: str = "", custom_state: Optional[Dict[str, float]] = None,
    mode: str = "composite", style_modifier: str = "", keyframe_count: int = 4,
) -> str:
    """Generate image prompt from attractor state. Modes: composite, split_view, sequence. Layer 2 (0 tokens)."""
    attractor_meta = None
    if custom_state is not None:
        for p in BOTANICAL_PARAMETER_NAMES:
            if p not in custom_state:
                return json.dumps({"error": f"Missing: {p}", "required": BOTANICAL_PARAMETER_NAMES})
        state = custom_state
    elif attractor_id in BOTANICAL_ATTRACTOR_PRESETS:
        attractor_meta = BOTANICAL_ATTRACTOR_PRESETS[attractor_id]
        state = attractor_meta["state"]
    else:
        return json.dumps({"error": "Provide attractor_id or custom_state",
                           "available": list(BOTANICAL_ATTRACTOR_PRESETS.keys())})
    vt, vd = _bot_nearest_visual(state)
    vdata = BOTANICAL_VISUAL_TYPES[vt]
    vocab = _bot_select_vocab(state)
    nc, cd = _bot_nearest_canonical(state)
    prefix = f"{style_modifier}, " if style_modifier else ""

    if mode == "composite":
        all_kw = list(vdata["keywords"])
        for ct in vocab.values(): all_kw.extend(ct)
        seen = set()
        unique = [kw for kw in all_kw if kw not in seen and not seen.add(kw)]
        return json.dumps({
            "mode": "composite", "prompt": prefix + ", ".join(unique),
            "nearest_visual_type": vt, "visual_distance": round(vd, 4), "nearest_canonical_state": nc,
            "optical_properties": vdata["optical"], "color_associations": vdata["color_associations"],
            "attractor": {"id": attractor_id or "custom",
                          "name": attractor_meta["name"] if attractor_meta else "Custom",
                          "basin_size": attractor_meta["basin_size"] if attractor_meta else None,
                          "classification": attractor_meta["classification"] if attractor_meta else "custom"},
            "state": {k: round(v, 4) for k, v in state.items()},
        }, indent=2)
    elif mode == "split_view":
        panels = {cat: {"prompt": prefix + ", ".join(terms), "terms": terms} for cat, terms in vocab.items()}
        return json.dumps({
            "mode": "split_view", "panels": panels, "nearest_visual_type": vt,
            "optical_properties": vdata["optical"], "color_associations": vdata["color_associations"],
            "attractor": {"id": attractor_id or "custom",
                          "name": attractor_meta["name"] if attractor_meta else "Custom",
                          "classification": attractor_meta["classification"] if attractor_meta else "custom"},
            "state": {k: round(v, 4) for k, v in state.items()},
        }, indent=2)
    elif mode == "sequence":
        best_preset, best_diff = None, float("inf")
        target_period = None
        if attractor_meta and attractor_meta.get("basin_size"):
            try: target_period = int(attractor_id.replace("period_", ""))
            except ValueError: pass
        if target_period is None: target_period = 30
        for pn, pc in BOTANICAL_RHYTHMIC_PRESETS.items():
            diff = abs(pc["period"] - target_period)
            if diff < best_diff: best_diff = diff; best_preset = pn
        cfg = BOTANICAL_RHYTHMIC_PRESETS[best_preset]
        sa = BOTANICAL_CANONICAL_STATES[cfg["state_a"]]
        sb = BOTANICAL_CANONICAL_STATES[cfg["state_b"]]
        period = cfg["period"]; step_size = max(1, period // keyframe_count)
        keyframes = []
        for ki in range(keyframe_count):
            step = (ki * step_size) % period; t = step / period
            ks = _bot_interp(sa, sb, t, cfg["pattern"])
            kvt, kvd = _bot_nearest_visual(ks)
            kvdata = BOTANICAL_VISUAL_TYPES[kvt]; kv = _bot_select_vocab(ks)
            all_kw = list(kvdata["keywords"])
            for ct in kv.values(): all_kw.extend(ct)
            seen = set()
            unique = [kw for kw in all_kw if kw not in seen and not seen.add(kw)]
            keyframes.append({"keyframe": ki, "step": step, "phase": round(t, 4),
                              "prompt": prefix + ", ".join(unique),
                              "nearest_visual_type": kvt, "visual_distance": round(kvd, 4),
                              "state": {k: round(v, 4) for k, v in ks.items()}})
        return json.dumps({
            "mode": "sequence", "preset_used": best_preset, "preset_period": period,
            "keyframe_count": keyframe_count, "keyframes": keyframes,
            "attractor": {"id": attractor_id or "custom",
                          "name": attractor_meta["name"] if attractor_meta else "Custom",
                          "classification": attractor_meta["classification"] if attractor_meta else "custom"},
        }, indent=2)
    else:
        return json.dumps({"error": f"Unknown mode: {mode}", "available": ["composite", "split_view", "sequence"]})

@mcp.tool()
def generate_botanical_sequence_prompts(
    preset_name: str, keyframe_count: int = 4, style_modifier: str = "",
) -> str:
    """Generate keyframe prompts from a Phase 2.6 rhythmic preset. Layer 2 (0 tokens)."""
    if preset_name not in BOTANICAL_RHYTHMIC_PRESETS:
        return json.dumps({"error": f"Unknown: {preset_name}", "available": list(BOTANICAL_RHYTHMIC_PRESETS.keys())})
    cfg = BOTANICAL_RHYTHMIC_PRESETS[preset_name]
    sa = BOTANICAL_CANONICAL_STATES[cfg["state_a"]]
    sb = BOTANICAL_CANONICAL_STATES[cfg["state_b"]]
    period = cfg["period"]; step_size = max(1, period // keyframe_count)
    prefix = f"{style_modifier}, " if style_modifier else ""
    keyframes = []
    for ki in range(keyframe_count):
        step = (ki * step_size) % period; t = step / period
        ks = _bot_interp(sa, sb, t, cfg["pattern"])
        kvt, kvd = _bot_nearest_visual(ks)
        kvdata = BOTANICAL_VISUAL_TYPES[kvt]; kv = _bot_select_vocab(ks)
        all_kw = list(kvdata["keywords"])
        for ct in kv.values(): all_kw.extend(ct)
        seen = set()
        unique = [kw for kw in all_kw if kw not in seen and not seen.add(kw)]
        keyframes.append({"keyframe": ki, "step": step, "phase": round(t, 4),
                          "prompt": prefix + ", ".join(unique),
                          "nearest_visual_type": kvt, "visual_distance": round(kvd, 4),
                          "state": {k: round(v, 4) for k, v in ks.items()}})
    return json.dumps({"preset": preset_name, "period": period,
                       "keyframe_count": keyframe_count, "keyframes": keyframes}, indent=2)


# ============================================================================
# AESTHETIC DECOMPOSITION — inverse pipeline: text description → 5D coordinates
# Layer 2: deterministic keyword matching against visual_types, 0 LLM tokens
# ============================================================================

_STOP = frozenset("a an the in on at to of for with by from and or but as is are was were be been being has have had do does did no not all its this that into over".split())

def _dec_tokenize(text: str):
    lower = text.lower()
    words = set(re.findall(r'[a-z]+(?:-[a-z]+)*', lower))
    return words, lower

def _dec_fragments(keyword: str) -> list:
    ws = keyword.lower().split()
    frags = []
    if len(ws) >= 3: frags.append(keyword.lower())
    for win in (4, 3, 2):
        for i in range(len(ws) - win + 1):
            chunk = ws[i:i+win]
            if any(len(w) > 3 and w not in _STOP for w in chunk):
                frags.append(' '.join(chunk))
    return frags

def _dec_score_type(vtype_data: dict, words: set, full_text: str) -> tuple:
    score, matched = 0.0, []
    # keyword fragments
    for kw in vtype_data.get("keywords", []):
        best_s, best_f = 0.0, None
        for frag in _dec_fragments(kw):
            if frag in full_text:
                if 1.0 > best_s: best_s, best_f = 1.0, frag
            else:
                fw = set(frag.split()) - _STOP
                if fw:
                    ov = len(fw & words) / len(fw)
                    ws = ov * 0.3
                    if ws > best_s: best_s, best_f = ws, frag
        if best_f and best_s > 0:
            score += best_s; matched.append(best_f)
    # optical properties
    for pv in vtype_data.get("optical", {}).values():
        pw = set(pv.lower().replace('_', ' ').split())
        ov = len(pw & words)
        if ov: score += 0.5 * (ov / len(pw)); matched.append(f"optical:{pv}")
    # color associations
    for col in vtype_data.get("color_associations", []):
        cl = col.lower()
        if cl in full_text:
            score += 0.4; matched.append(f"color:{col}")
        else:
            cw = set(cl.split()) - _STOP
            if cw and len(cw & words) > 0:
                score += 0.2 * (len(cw & words) / len(cw))
    return score, matched

def _dec_softmax(scores: dict, temp: float = 1.5) -> dict:
    if not scores or max(scores.values()) == 0:
        n = len(scores)
        return {k: 1.0/n for k in scores} if n else {}
    mx = max(scores.values())
    exps = {k: math.exp((v - mx) / temp) for k, v in scores.items()}
    tot = sum(exps.values())
    return {k: v/tot for k, v in exps.items()}

def _dec_botanical(description: str) -> dict:
    """Core decomposition: text → 5D botanical coordinates. Deterministic, 0 tokens."""
    words, full_text = _dec_tokenize(description)
    type_scores, all_matched, optical_matches, color_matches = {}, [], {}, []
    for vid, vd in BOTANICAL_VISUAL_TYPES.items():
        sc, mt = _dec_score_type(vd, words, full_text)
        type_scores[vid] = sc
        all_matched.extend(mt)
        for m in mt:
            if m.startswith("optical:"):
                val = m.split(":", 1)[1]
                for pn, pval in vd.get("optical", {}).items():
                    if pval == val: optical_matches[pn] = val
    color_matches = [m.split(":", 1)[1] for m in all_matched if m.startswith("color:")]
    max_score = max(type_scores.values()) if type_scores else 0
    n_kw = max((len(vd.get("keywords", [])) for vd in BOTANICAL_VISUAL_TYPES.values()), default=5)
    max_possible = n_kw * 1.0 + 3 * 0.5 + 5 * 0.4  # keywords + optical + colors
    confidence = min(1.0, max_score / max_possible) if max_possible > 0 else 0.0
    if confidence < 0.05:
        return {"domain_id": "botanical_growth", "coordinates": {p: 0.5 for p in BOTANICAL_PARAMETER_NAMES},
                "confidence": 0.0, "nearest_type": "", "type_scores": type_scores,
                "matched_fragments": [], "optical_match": {}, "color_matches": []}
    weights = _dec_softmax(type_scores)
    coords = {p: 0.0 for p in BOTANICAL_PARAMETER_NAMES}
    for vid, vd in BOTANICAL_VISUAL_TYPES.items():
        w = weights.get(vid, 0)
        if w > 0:
            for p in BOTANICAL_PARAMETER_NAMES:
                coords[p] += w * vd["center"].get(p, 0)
    coords = {k: round(v, 4) for k, v in coords.items()}
    nearest = max(type_scores, key=type_scores.get)
    nc = BOTANICAL_VISUAL_TYPES[nearest]["center"]
    dist = math.sqrt(sum((coords.get(p, 0) - nc.get(p, 0))**2 for p in BOTANICAL_PARAMETER_NAMES))
    unique_frags = list(dict.fromkeys(m for m in all_matched if not m.startswith(("optical:", "color:"))))
    return {"domain_id": "botanical_growth", "coordinates": coords,
            "confidence": round(confidence, 4), "nearest_type": nearest,
            "nearest_type_distance": round(dist, 4),
            "type_scores": {k: round(v, 3) for k, v in type_scores.items()},
            "type_weights": {k: round(v, 4) for k, v in weights.items()},
            "matched_fragments": unique_frags[:10],
            "optical_match": optical_matches, "color_matches": color_matches}

@mcp.tool()
def decompose_botanical_from_description(description: str) -> str:
    """Decompose text description into botanical 5D coordinates. Layer 2 (0 tokens).

    Inverse of prompt generation: takes an image description (from Claude vision
    or user text) and recovers the botanical growth parameter coordinates that
    best match, using keyword matching against the 6 visual vocabulary types.

    Args:
        description: Text describing a botanical scene or image.

    Returns:
        JSON with coordinates, confidence, nearest_type, matched_fragments.
        Confidence measures how much botanical vocabulary is present (0-1).
    """
    return json.dumps(_dec_botanical(description), indent=2)

@mcp.tool()
def validate_botanical_decomposition_fidelity() -> str:
    """Round-trip fidelity test: visual type keywords → decompose → compare to centers. Layer 2 (0 tokens)."""
    results = []
    for vid, vd in BOTANICAL_VISUAL_TYPES.items():
        desc = ". ".join(vd["keywords"])
        r = _dec_botanical(desc)
        errs = {p: round(abs(vd["center"].get(p, 0) - r["coordinates"].get(p, 0)), 4) for p in BOTANICAL_PARAMETER_NAMES}
        avg_err = sum(errs.values()) / len(errs)
        results.append({"type_id": vid, "correct_nearest": r["nearest_type"] == vid,
                         "reconstruction_error": round(avg_err, 4), "confidence": r["confidence"],
                         "matched_count": len(r["matched_fragments"]), "param_errors": errs})
    correct = sum(1 for r in results if r["correct_nearest"])
    avg_e = sum(r["reconstruction_error"] for r in results) / len(results)
    return json.dumps({"domain_id": "botanical_growth", "total_types": len(results),
                        "nearest_accuracy": round(correct / len(results), 3),
                        "mean_reconstruction_error": round(avg_e, 4),
                        "per_type_results": results}, indent=2)


# ============================================================================
# DOMAIN REGISTRY + SERVER INFO
# ============================================================================

@mcp.tool()
def get_botanical_domain_registry_config() -> str:
    """Get domain config for Tier 4D emergent attractor discovery integration."""
    rp = {n: {"name": n, "period": c["period"], "state_a_id": c["state_a"], "state_b_id": c["state_b"],
              "pattern": c["pattern"], "description": c["description"]} for n, c in BOTANICAL_RHYTHMIC_PRESETS.items()}
    rv = {vt: vd["keywords"] for vt, vd in BOTANICAL_VISUAL_TYPES.items()}
    return json.dumps({
        "domain_id": "botanical", "display_name": "Botanical Growth Stages",
        "description": "Plant phenology and ecological succession aesthetic composition",
        "mcp_server": "botanical-growth-stages-mcp",
        "parameter_names": BOTANICAL_PARAMETER_NAMES,
        "state_coordinates": BOTANICAL_CANONICAL_STATES,
        "presets": rp, "vocabulary": rv,
        "periods": sorted(set(c["period"] for c in BOTANICAL_RHYTHMIC_PRESETS.values())),
        "attractor_presets": {aid: {"name": ad["name"], "basin_size": ad["basin_size"],
                                     "classification": ad["classification"], "state": ad["state"]}
                              for aid, ad in BOTANICAL_ATTRACTOR_PRESETS.items()},
        "domain_registry_ready": True,
    }, indent=2)

@mcp.tool()
def get_server_info() -> str:
    """Get information about the Botanical Growth Stages MCP server."""
    return json.dumps({
        "name": "Botanical Growth Stages MCP",
        "version": "1.0.0-phase2.7+tier4d",
        "architecture": "three_layer_olog",
        "description": (
            "Plant phenology and ecological succession composition. "
            "Negentropy complement to patina-weathering-mcp: patina tracks "
            "material decay, botanical tracks biological construction. "
            "Together they complete the full Temporal axis."
        ),
        "domain_coverage": {
            "growth_stages": len(GROWTH_STAGES), "plant_forms": len(PLANT_FORMS),
            "biome_contexts": len(BIOME_CONTEXTS), "canonical_states": len(BOTANICAL_CANONICAL_STATES),
            "visual_types": len(BOTANICAL_VISUAL_TYPES), "parameter_dimensions": BOTANICAL_DIMENSIONALITY,
        },
        "phase_2_6": {
            "presets": list(BOTANICAL_RHYTHMIC_PRESETS.keys()),
            "periods": sorted(set(c["period"] for c in BOTANICAL_RHYTHMIC_PRESETS.values())),
        },
        "phase_2_7": {
            "attractors": list(BOTANICAL_ATTRACTOR_PRESETS.keys()),
            "prompt_modes": ["composite", "split_view", "sequence"],
        },
        "temporal_axis": "Patina (entropy/decay) ←→ Botanical (negentropy/growth)",
        "cost_model": "0 tokens Layers 1-2, creative synthesis at Layer 3",
    }, indent=2)


if __name__ == "__main__":
    mcp.run()
