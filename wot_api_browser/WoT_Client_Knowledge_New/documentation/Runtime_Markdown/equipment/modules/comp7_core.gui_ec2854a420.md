# comp7_core.gui

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_core.gui
- **Objects:** 4
- **Updated:** 2026-12-02 10:58:30

## Objects

### comp7_core.gui

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/comp7_core/gui/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "Scaleform", 
    "_initBattleCtrlIDs", 
    "absolute_import", 
    "battle_constants", 
    "battle_control", 
    "battle_results", 
    "comp7_core_constants", 
    "impl", 
    "ingame_help", 
    "initBattleCtrlIDs", 
    "initCoreGuiTypes"
  ]
}

**Additional Topics:** User Interface

### comp7_core.gui._initBattleCtrlIDs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### comp7_core.gui.initBattleCtrlIDs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiConstants, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### comp7_core.gui.initCoreGuiTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- comp7_core.gui - **IMPORTS** -> comp7_core.gui.battle_results (Runtime module namespace reference)
- comp7_core.gui - **IMPORTS** -> comp7_core.gui.Scaleform (Runtime module namespace reference)
- comp7_core.gui - **IMPORTS** -> gui.battle_control.battle_constants (Runtime module namespace reference)
- comp7_core.gui - **IMPORTS** -> comp7_core.gui.ingame_help (Runtime module namespace reference)
- comp7_core.gui - **IMPORTS** -> comp7_core.gui.battle_control (Runtime module namespace reference)
- comp7_core.gui - **IMPORTS** -> comp7_core.gui.comp7_core_constants (Runtime module namespace reference)
- comp7_core.gui - **IMPORTS** -> comp7_core.gui.impl (Runtime module namespace reference)