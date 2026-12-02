# fun_random.gui.Scaleform.daapi.view.battle.hint_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/fun_random.gui.Scaleform.daapi.view.battle.hint_panel
- **Objects:** 3
- **Updated:** 2026-12-02 10:59:19

## Objects

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/Scaleform/daapi/view/battle/hint_panel/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "FunRandomBattleHintPanel", 
    "absolute_import", 
    "component", 
    "hint_panel_plugin", 
    "plugins"
  ]
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.FunRandomBattleHintPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_createPlugins"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel"
  ]
}

### fun_random.gui.Scaleform.daapi.view.battle.hint_panel.FunRandomBattleHintPanel._createPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.battle.hint_panel.FunRandomBattleHintPanel"
}

## Relationships

- fun_random.gui.Scaleform.daapi.view.battle.hint_panel - **IMPORTS** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.hint_panel_plugin (Runtime module namespace reference)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel - **IMPORTS** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.component (Runtime module namespace reference)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.FunRandomBattleHintPanel - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.hint_panel.component.BattleHintPanel (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel.FunRandomBattleHintPanel - **DECLARES_METHOD** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.FunRandomBattleHintPanel._createPlugins (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.battle.hint_panel - **IMPORTS** -> fun_random.gui.Scaleform.daapi.view.battle.hint_panel.plugins (Runtime module namespace reference)