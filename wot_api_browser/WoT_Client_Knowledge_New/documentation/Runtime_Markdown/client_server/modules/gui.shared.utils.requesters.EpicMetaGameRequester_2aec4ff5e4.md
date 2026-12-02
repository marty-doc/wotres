# gui.shared.utils.requesters.EpicMetaGameRequester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.shared.utils.requesters.EpicMetaGameRequester
- **Objects:** 25
- **Updated:** 2026-12-02 11:17:25

## Objects

### gui.shared.utils.requesters.EpicMetaGameRequester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/requesters/EpicMetaGameRequester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "EpicMetaGameRequester", 
    "IEpicMetaGameRequester", 
    "absolute_import", 
    "division", 
    "old_div", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getDefaultDataValue", 
    "_preprocessValidData", 
    "getCacheValue", 
    "getCacheValueByPath"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester._getDefaultDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester.getCacheValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester.getCacheValueByPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Missions and Objectives

### gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "averageXP", 
    "battleCount", 
    "playerLevelInfo", 
    "seasonData", 
    "selectedSkills", 
    "skillLevels", 
    "skillPoints"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IEpicMetaGameRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester.averageXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester.battleCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester.playerLevelInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester.seasonData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester.selectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester.skillLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester.skillPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "averageXP", 
    "battleCount", 
    "playerLevelInfo", 
    "seasonData", 
    "selectedSkills", 
    "skillLevels", 
    "skillPoints"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester.averageXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester.battleCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester.playerLevelInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester.seasonData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester.selectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester.skillLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester.skillPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.EpicMetaGameRequester.old_div

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester.playerLevelInfo (Runtime property descriptor)
- gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester.averageXP (Runtime property descriptor)
- gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester.seasonData (Runtime property descriptor)
- gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester.skillLevels (Runtime property descriptor)
- gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester.battleCount (Runtime property descriptor)
- gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester.skillPoints (Runtime property descriptor)
- gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.EpicMetaGameRequester.IEpicMetaGameRequester.selectedSkills (Runtime class dictionary)
- gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.EpicMetaGameRequester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.EpicMetaGameRequester - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IEpicMetaGameRequester (Runtime class __bases__)
- gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester.playerLevelInfo (Runtime property descriptor)
- gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester.averageXP (Runtime property descriptor)
- gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester.seasonData (Runtime property descriptor)
- gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester.skillLevels (Runtime property descriptor)
- gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester.battleCount (Runtime property descriptor)
- gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester.skillPoints (Runtime property descriptor)
- gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester.selectedSkills (Runtime class dictionary)
- gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.EpicMetaGameRequester.EpicMetaGameRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.EpicMetaGameRequester - **IMPORTS** -> BigWorld (Runtime module namespace reference)