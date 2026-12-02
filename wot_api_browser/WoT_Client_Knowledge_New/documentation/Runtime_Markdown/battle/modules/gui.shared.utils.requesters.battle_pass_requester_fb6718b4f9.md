# gui.shared.utils.requesters.battle_pass_requester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.shared.utils.requesters.battle_pass_requester
- **Objects:** 27
- **Updated:** 2026-12-02 11:17:30

## Objects

### gui.shared.utils.requesters.battle_pass_requester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/requesters/battle_pass_requester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BATTLE_PASS_PDATA_KEY", 
    "BattlePassRequester", 
    "BigWorld", 
    "IBattlePassRequester", 
    "absolute_import"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester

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

### gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester._getDefaultDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester.getCacheValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester.getCacheValueByPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, File System and Packages, User Interface

### gui.shared.utils.requesters.battle_pass_requester.BATTLE_PASS_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battlePass

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "getActiveChapterID", 
    "getChapterStats", 
    "getCurrentLevelByChapterID", 
    "getNonChapterPoints", 
    "getPointsByChapterID", 
    "getPointsForVehicle", 
    "getSeasonID", 
    "getState"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IBattlePassRequester"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getActiveChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getChapterStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getCurrentLevelByChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getNonChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getPointsByChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getPointsForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getActiveChapterID", 
    "getChapterStats", 
    "getCurrentLevelByChapterID", 
    "getNonChapterPoints", 
    "getPointsByChapterID", 
    "getPointsForVehicle", 
    "getSeasonID", 
    "getState"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getActiveChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getChapterStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getCurrentLevelByChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getNonChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getPointsByChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getPointsForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IBattlePassRequester (Runtime class __bases__)
- gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getState (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getActiveChapterID (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getChapterStats (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getCurrentLevelByChapterID (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getPointsByChapterID (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getNonChapterPoints (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getPointsForVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester.getSeasonID (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.battle_pass_requester.BattlePassRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getState (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getActiveChapterID (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getChapterStats (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getCurrentLevelByChapterID (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getPointsByChapterID (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getNonChapterPoints (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getPointsForVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.battle_pass_requester.IBattlePassRequester.getSeasonID (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.battle_pass_requester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.battle_pass_requester - **IMPORTS** -> BigWorld (Runtime module namespace reference)