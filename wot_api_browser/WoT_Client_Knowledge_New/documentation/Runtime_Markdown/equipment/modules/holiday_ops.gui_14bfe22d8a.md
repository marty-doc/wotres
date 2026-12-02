# holiday_ops.gui

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.gui
- **Objects:** 3
- **Updated:** 2026-12-02 11:18:27

## Objects

### holiday_ops.gui

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "Scaleform", 
    "absolute_import", 
    "battle_control", 
    "battle_results", 
    "game_control", 
    "ho_constants", 
    "impl", 
    "registerHolidayOpsBonuses", 
    "registerHolidayOpsTextFormatters", 
    "server_events", 
    "shared", 
    "shop"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.registerHolidayOpsBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.registerHolidayOpsTextFormatters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

## Relationships

- holiday_ops.gui - **IMPORTS** -> holiday_ops.gui.shop (Runtime module namespace reference)
- holiday_ops.gui - **IMPORTS** -> holiday_ops.gui.shared (Runtime module namespace reference)
- holiday_ops.gui - **IMPORTS** -> holiday_ops.gui.game_control (Runtime module namespace reference)
- holiday_ops.gui - **IMPORTS** -> holiday_ops.gui.Scaleform (Runtime module namespace reference)
- holiday_ops.gui - **IMPORTS** -> holiday_ops.gui.battle_control (Runtime module namespace reference)
- holiday_ops.gui - **IMPORTS** -> holiday_ops.gui.battle_results (Runtime module namespace reference)
- holiday_ops.gui - **IMPORTS** -> holiday_ops.gui.ho_constants (Runtime module namespace reference)
- holiday_ops.gui - **IMPORTS** -> holiday_ops.gui.server_events (Runtime module namespace reference)
- holiday_ops.gui - **IMPORTS** -> holiday_ops.gui.impl (Runtime module namespace reference)