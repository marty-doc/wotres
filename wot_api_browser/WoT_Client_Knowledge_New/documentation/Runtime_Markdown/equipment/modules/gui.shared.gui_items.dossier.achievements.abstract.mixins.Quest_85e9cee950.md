# gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest
- **Objects:** 3
- **Updated:** 2026-12-02 11:16:38

## Objects

### gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/dossier/achievements/abstract/mixins/Quest.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "Quest", 
    "absolute_import", 
    "validators"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest.Quest

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "checkIsValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest.Quest.checkIsValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, block, name, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest.Quest"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy

## Relationships

- gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest.Quest - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest.Quest - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest.Quest.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest - **IMPORTS** -> gui.shared.gui_items.dossier.achievements.validators (Runtime module namespace reference)