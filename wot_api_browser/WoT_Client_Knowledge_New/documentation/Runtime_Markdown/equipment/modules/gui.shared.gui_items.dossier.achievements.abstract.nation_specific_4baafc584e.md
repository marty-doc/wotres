# gui.shared.gui_items.dossier.achievements.abstract.nation_specific

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.gui_items.dossier.achievements.abstract.nation_specific
- **Objects:** 20
- **Updated:** 2026-12-02 11:16:38

## Objects

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/gui_items/dossier/achievements/abstract/nation_specific.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "NationSpecificAchievement", 
    "SimpleProgressAchievement", 
    "absolute_import", 
    "cache", 
    "cmp", 
    "getDossiersCache", 
    "nationSortKeyByIndex"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_LIST_NAME", 
    "_NATIONAL_VEHICLES", 
    "_compare", 
    "_getAllSuitableVehicles", 
    "_getDoneStatus", 
    "_nationID", 
    "_readLevelUpTotalValue", 
    "_readValue", 
    "getNationID", 
    "getVehiclesListTitle", 
    "makeFullName"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement._getAllSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement._getDoneStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement._readLevelUpTotalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement._readValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement.getNationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement.getVehiclesListTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement.makeFullName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_progressValue", 
    "_readLevelUpTotalValue", 
    "_readLevelUpValue", 
    "_readProgressValue", 
    "getProgressValue", 
    "hasProgress", 
    "isInNear"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement._readLevelUpTotalValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement._readLevelUpValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement._readProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement.getProgressValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement.hasProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement.isInNear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.cmp

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.getDossiersCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.shared.gui_items.dossier.achievements.abstract.nation_specific.nationSortKeyByIndex

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (index)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement.hasProgress (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement.getProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.nation_specific.SimpleProgressAchievement.isInNear (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement - **INHERITS** -> gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement._getDoneStatus (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement.getVehiclesListTitle (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement.makeFullName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement._compare (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement.getNationID (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement._readValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement - **DECLARES_METHOD** -> gui.shared.gui_items.dossier.achievements.abstract.nation_specific.NationSpecificAchievement._getAllSuitableVehicles (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.nation_specific - **IMPORTS** -> dossiers2.custom.cache (Runtime module namespace reference)