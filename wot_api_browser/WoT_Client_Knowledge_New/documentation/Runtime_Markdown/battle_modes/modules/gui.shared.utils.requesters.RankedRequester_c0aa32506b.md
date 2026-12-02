# gui.shared.utils.requesters.RankedRequester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.shared.utils.requesters.RankedRequester
- **Objects:** 30
- **Updated:** 2026-12-02 11:17:27

## Objects

### gui.shared.utils.requesters.RankedRequester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/requesters/RankedRequester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "IRankedRequester", 
    "RankedRequester", 
    "absolute_import"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester._getDefaultDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester.getCacheValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester.getCacheValueByPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, File System and Packages, User Interface

### gui.shared.utils.requesters.RankedRequester.IRankedRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "accRank", 
    "dailyBonusBattles", 
    "divisionsStats", 
    "maxRank", 
    "persistentBonusBattles", 
    "season", 
    "seasonEfficiencyStamp", 
    "seasonStepsCount", 
    "shields", 
    "stepsCount"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RankedRequester.IRankedRequester.accRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.IRankedRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RankedRequester.IRankedRequester.dailyBonusBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.IRankedRequester"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.shared.utils.requesters.RankedRequester.IRankedRequester.divisionsStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.IRankedRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RankedRequester.IRankedRequester.maxRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.IRankedRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RankedRequester.IRankedRequester.persistentBonusBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.IRankedRequester"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.shared.utils.requesters.RankedRequester.IRankedRequester.season

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.IRankedRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RankedRequester.IRankedRequester.seasonEfficiencyStamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.IRankedRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RankedRequester.IRankedRequester.seasonStepsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.IRankedRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RankedRequester.IRankedRequester.shields

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.IRankedRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RankedRequester.IRankedRequester.stepsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.IRankedRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RankedRequester.RankedRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "accRank", 
    "dailyBonusBattles", 
    "divisionsStats", 
    "maxRank", 
    "persistentBonusBattles", 
    "season", 
    "seasonEfficiencyStamp", 
    "seasonStepsCount", 
    "shields", 
    "stepsCount"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IRankedRequester"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RankedRequester.RankedRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RankedRequester.RankedRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RankedRequester.RankedRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.RankedRequester.RankedRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RankedRequester.RankedRequester.accRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.RankedRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RankedRequester.RankedRequester.dailyBonusBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.RankedRequester"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.shared.utils.requesters.RankedRequester.RankedRequester.divisionsStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.RankedRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RankedRequester.RankedRequester.maxRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.RankedRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RankedRequester.RankedRequester.persistentBonusBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.RankedRequester"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.shared.utils.requesters.RankedRequester.RankedRequester.season

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.RankedRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RankedRequester.RankedRequester.seasonEfficiencyStamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.RankedRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RankedRequester.RankedRequester.seasonStepsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.RankedRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RankedRequester.RankedRequester.shields

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.RankedRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.RankedRequester.RankedRequester.stepsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.RankedRequester.RankedRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- gui.shared.utils.requesters.RankedRequester.RankedRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.RankedRequester.RankedRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRankedRequester (Runtime class __bases__)
- gui.shared.utils.requesters.RankedRequester.RankedRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.RankedRequester.RankedRequester.seasonStepsCount (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.RankedRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.RankedRequester.RankedRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.RankedRequester.RankedRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.RankedRequester.RankedRequester.seasonEfficiencyStamp (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.RankedRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.RankedRequester.RankedRequester.season (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.RankedRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.RankedRequester.RankedRequester.maxRank (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.RankedRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.RankedRequester.RankedRequester.dailyBonusBattles (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.RankedRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.RankedRequester.RankedRequester.accRank (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.RankedRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.RankedRequester.RankedRequester.divisionsStats (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.RankedRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.RankedRequester.RankedRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.RankedRequester.RankedRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.RankedRequester.RankedRequester.persistentBonusBattles (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.RankedRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.RankedRequester.RankedRequester.stepsCount (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.RankedRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.RankedRequester.RankedRequester.shields (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.IRankedRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.RankedRequester.IRankedRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.RankedRequester.IRankedRequester.seasonStepsCount (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.IRankedRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.RankedRequester.IRankedRequester.seasonEfficiencyStamp (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.IRankedRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.RankedRequester.IRankedRequester.season (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.IRankedRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.RankedRequester.IRankedRequester.maxRank (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.IRankedRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.RankedRequester.IRankedRequester.dailyBonusBattles (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.IRankedRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.RankedRequester.IRankedRequester.accRank (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.IRankedRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.RankedRequester.IRankedRequester.divisionsStats (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.IRankedRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.RankedRequester.IRankedRequester.persistentBonusBattles (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.IRankedRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.RankedRequester.IRankedRequester.stepsCount (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.IRankedRequester - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.RankedRequester.IRankedRequester.shields (Runtime property descriptor)
- gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.RankedRequester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.RankedRequester - **IMPORTS** -> BigWorld (Runtime module namespace reference)