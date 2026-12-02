# gui.shared.gui_items.dossier.achievements.abstract.mixins.Fortification

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.dossier.achievements.abstract.mixins.Fortification
- **Objects:** 3
- **Updated:** 2026-12-02 11:16:38

## Objects

### gui.shared.gui_items.dossier.achievements.abstract.mixins.Fortification

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/dossier/achievements/abstract/mixins/Fortification.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "Fortification", 
    "absolute_import", 
    "validators"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.mixins.Fortification.Fortification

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

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.mixins.Fortification.Fortification.checkIsValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, block, name, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.mixins.Fortification.Fortification"
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- gui.shared.gui_items.dossier.achievements.abstract.mixins.Fortification.Fortification - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.Fortification.Fortification - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.Fortification.Fortification.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.mixins.Fortification - **IMPORTS** -> gui.shared.gui_items.dossier.achievements.validators (Runtime module namespace reference)