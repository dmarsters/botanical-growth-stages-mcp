# Botanical Growth Stages MCP Server

**Category**: Aesthetic Domain Brick  
**Version**: 1.0.0 (Phase 2.7 + Tier 4D)  
**Architecture**: Three-layer olog  
**Cost Model**: 0 tokens Layers 1–2, creative synthesis at Layer 3

## Overview

Plant phenology and ecological succession composition covering the full lifecycle from seed dormancy through old-growth climax forest. Maps growth stages, plant forms, biome contexts, and seasonal cycles into deterministic visual vocabularies drawn from botanical science, forestry, and botanical illustration tradition.

**Temporal axis complement**: This is the **negentropy** counterpart to `patina-weathering-mcp`. Patina tracks material decay over time; botanical growth tracks biological construction over time. Together they represent the full Temporal axis — entropy AND negentropy:

```
Patina & Weathering (entropy/decay) ←→ Botanical Growth (negentropy/construction)
```

## Domain Taxonomy

### 12 Growth Stages

| Stage | Phenology Phase | Duration |
|---|---|---|
| Seed / Dormancy | pre-emergence | Weeks to years |
| Germination / Emergence | emergence | Days to weeks |
| Seedling / Juvenile | vegetative_early | Weeks to months |
| Vegetative Growth | vegetative_active | Months to years |
| Bud Formation | reproductive_initiation | Days to weeks |
| Full Bloom / Anthesis | flowering | Days to weeks |
| Fruiting / Seed Set | fruiting | Weeks to months |
| Autumn Senescence | senescence | Weeks |
| Winter Dormancy | dormancy | Months |
| Spring Flush / Bud Break | bud_break | Days to weeks |
| Old Growth / Mature Ecosystem | climax | Decades to millennia |
| Bare Ground / Pioneer Stage | pre-succession | Variable |

Each stage includes 5 visual markers, color palette, structural character, and phenology phase.

### 9 Plant Forms

Deciduous Tree · Evergreen Tree · Shrub · Herbaceous Perennial · Annual · Vine/Climber · Succulent/Xerophyte · Grass/Graminoid · Fern/Moss/Bryophyte

### 6 Biome Contexts

Temperate Deciduous · Tropical Rainforest · Arid Desert · Boreal Taiga · Alpine Montane · Wetland Riparian

### 5D Parameter Space

| Parameter | Range | Meaning |
|---|---|---|
| `growth_stage` | 0–1 | Seed/dormant → old growth climax |
| `vitality` | 0–1 | Stressed/dying → peak health |
| `structural_complexity` | 0–1 | Simple/single → multi-layered ecosystem |
| `reproductive_state` | 0–1 | Purely vegetative → peak reproductive display |
| `seasonal_position` | 0–1 | Deep winter → peak summer |

### 12 Canonical States

`seed_dormant` · `germination` · `seedling` · `vegetative_growth` · `tight_bud` · `full_bloom` · `fruit_heavy` · `autumn_senescence` · `winter_dormant` · `spring_flush` · `old_growth` · `bare_soil`

### 6 Visual Types

`dormant_minimal` · `emergent_tender` · `lush_canopy` · `floral_display` · `senescent_rich` · `ecosystem_complex`

## Phase 2.6 — Rhythmic Presets

| Preset | Period | States | Pattern | Role |
|---|---|---|---|---|
| `seasonal_cycle` | 16 | winter_dormant ↔ vegetative_growth | sinusoidal | Shared patina/grading period 16 |
| `deciduous_breathing` | 18 | autumn_senescence ↔ spring_flush | sinusoidal | Shared nuclear/splash/patina/grading |
| `bloom_pulse` | 22 | tight_bud ↔ full_bloom | sinusoidal | Shared catastrophe/heraldic/splash/grading |
| `fruit_pendulum` | 24 | full_bloom ↔ fruit_heavy | sinusoidal | Shared patina/grading period 24 |
| `succession_wave` | 30 | bare_soil ↔ old_growth | sinusoidal | **LCM hub** full-system sync |

## Phase 2.7 — Attractor Presets

| Preset | Basin | Class | Character |
|---|---|---|---|
| `period_30` | 11.6% | lcm_sync | Mid-succession woodland — vigorous, dappled |
| `period_29` | 8.4% | lcm_sync | Late spring garden — layered, approaching bloom |
| `period_19` | 7.4% | novel | Bud break threshold — maximum stored potential |
| `period_28` | 2.4% | novel | Late summer tension — bloom + first senescence |
| `period_60` | 4.0% | harmonic | Full annual cycle long representation |
| `bifurcation_edge` | — | curated | Vegetative/reproductive decision point |
| `organic_complexity` | — | curated | Cathedral old-growth forest — centuries of life |

## Tool Catalog (21 tools)

### Layer 1 — Pure Taxonomy (0 tokens)

| Tool | Purpose |
|---|---|
| `list_growth_stages` | All 12 growth stages |
| `get_growth_stage_details` | Full spec with visual markers and color palette |
| `list_plant_forms` | All 9 plant form categories |
| `get_plant_form_details` | Full spec for one form |
| `list_biome_contexts` | All 6 biome contexts |
| `get_botanical_canonical_states` | 12 canonical states with 5D coords |
| `get_botanical_visual_types` | 6 visual types with keywords + optical |

### Layer 2 — Deterministic Mapping (0 tokens)

| Tool | Purpose |
|---|---|
| `classify_botanical_intent` | Intent → stage + form + season |
| `map_botanical_parameters` | Stage → visual parameters + vocabulary |
| `list_botanical_rhythmic_presets` | 5 Phase 2.6 preset catalog |
| `apply_botanical_rhythmic_preset` | Generate full oscillation sequence |
| `generate_botanical_rhythmic_sequence` | Custom oscillation between any two states |
| `compute_botanical_distance` | 5D Euclidean distance between states |
| `compute_botanical_trajectory` | Smooth morphospace trajectory |
| `extract_botanical_visual_vocabulary` | Coords → image-gen keywords + optical |
| `list_botanical_attractor_presets` | 7 Phase 2.7 attractor catalog |
| `generate_botanical_attractor_prompt` | Attractor → composite/split/sequence prompt |
| `generate_botanical_sequence_prompts` | Rhythmic preset → keyframe prompts |

### Layer 3 — Claude Synthesis Interface

| Tool | Purpose |
|---|---|
| `enhance_botanical_prompt` | Full enhancement package for Claude composition |

### Utility

| Tool | Purpose |
|---|---|
| `get_botanical_domain_registry_config` | Tier 4D integration data |
| `get_server_info` | Server metadata and capabilities |

## Deployment

### FastMCP Cloud

```bash
fastmcp deploy botanical_growth_stages_mcp.py:mcp
```

### Local

```bash
pip install fastmcp
python botanical_growth_stages_mcp.py
```

## Usage Workflow

```
1. classify_botanical_intent("ancient oak in full autumn colour with acorns")
   → stage: autumn_senescence, form: tree_deciduous

2. map_botanical_parameters(stage_id="autumn_senescence", plant_form="tree_deciduous")
   → visual type, vocabulary, color palette, structural character

3. enhance_botanical_prompt(user_intent="...", intensity="dramatic")
   → complete structured data for Claude to synthesize final prompt
```

## Functorial Connections

- **Botanical × Patina**: Growth (negentropy) vs decay (entropy) — the full temporal axis
- **Botanical × Stage Lighting**: How canopy density filters and modifies light quality
- **Botanical × Color Grading**: Seasonal palette shifts mapping to grading warmth/saturation
- **Botanical × Diatom Morph**: Biological pattern formation at micro vs macro scale
- **Botanical × Splash Aesthetics**: Sap flow, rain on leaves, morning dew mechanics

## Compatible Servers

`patina-weathering-mcp` · `stage-lighting-mcp` · `film-color-grading-mcp` · `catastrophe-morph-mcp` · `diatom-morphology-mcp` · `surface-design-aesthetics` · `microscopy-aesthetics-mcp` · `splash-aesthetics-mcp` · `aesthetic-dynamics-core` · `composition-graph-mcp`

## Science Foundation

Plant phenology (BBCH scale) · Ecological succession theory (Clements, Gleason) · Forestry science (stand dynamics) · Botanical illustration tradition · Leaf senescence biochemistry (chlorophyll withdrawal, anthocyanin production)
