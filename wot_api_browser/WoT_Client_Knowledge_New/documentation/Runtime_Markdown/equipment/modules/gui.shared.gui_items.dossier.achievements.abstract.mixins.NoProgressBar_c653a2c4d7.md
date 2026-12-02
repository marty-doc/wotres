# gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar
- **Objects:** 4
- **Updated:** 2026-12-02 11:16:38

## Objects

### gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/dossier/achievements/abstract/mixins/NoProgressBar.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "NoProgressBar"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_readLevelUpTotalValue", 
    "_readLevelUpValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar._readLevelUpTotalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar._readLevelUpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar"
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar._readLevelUpTotalValue (Runtime class dictionary)