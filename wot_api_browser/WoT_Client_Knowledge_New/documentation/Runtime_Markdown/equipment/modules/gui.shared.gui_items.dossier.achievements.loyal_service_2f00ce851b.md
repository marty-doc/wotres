# gui.shared.gui_items.dossier.achievements.loyal_service

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.dossier.achievements.loyal_service
- **Objects:** 4
- **Updated:** 2026-12-02 11:16:40

## Objects

### gui.shared.gui_items.dossier.achievements.loyal_service

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/dossier/achievements/loyal_service.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "DeprecatedAchievement", 
    "LoyalServiceAchievement", 
    "absolute_import", 
    "backport", 
    "i18n"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.loyal_service.DeprecatedAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated", 
    "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.loyal_service.LoyalServiceAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getUserDescription"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.DeprecatedAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.loyal_service.LoyalServiceAchievement.getUserDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.loyal_service.LoyalServiceAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- gui.shared.gui_items.dossier.achievements.loyal_service - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.loyal_service.DeprecatedAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.loyal_service.DeprecatedAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.loyal_service - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.loyal_service.LoyalServiceAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.DeprecatedAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.loyal_service.LoyalServiceAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.loyal_service.LoyalServiceAchievement.getUserDescription (Runtime class dictionary)