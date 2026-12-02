# gui.mapbox

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.mapbox
- **Objects:** 1
- **Updated:** 2026-12-02 11:14:34

## Objects

### gui.mapbox

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/mapbox/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "mapbox_bonus_packers", 
    "mapbox_helpers", 
    "mapbox_survey_helper", 
    "mapbox_survey_manager"
  ]
}

**Additional Topics:** User Interface

## Relationships

- gui.mapbox - **IMPORTS** -> gui.mapbox.mapbox_survey_manager (Runtime module namespace reference)
- gui.mapbox - **IMPORTS** -> gui.mapbox.mapbox_survey_helper (Runtime module namespace reference)
- gui.mapbox - **IMPORTS** -> gui.mapbox.mapbox_helpers (Runtime module namespace reference)
- gui.mapbox - **IMPORTS** -> gui.mapbox.mapbox_bonus_packers (Runtime module namespace reference)