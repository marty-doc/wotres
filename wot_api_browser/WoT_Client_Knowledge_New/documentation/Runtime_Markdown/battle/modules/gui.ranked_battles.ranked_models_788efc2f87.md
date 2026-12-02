# gui.ranked_battles.ranked_models

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.ranked_battles.ranked_models
- **Objects:** 142
- **Updated:** 2026-12-02 11:15:58

## Objects

### gui.ranked_battles.ranked_models

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/ranked_battles/ranked_models.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "AlertData", 
    "BattleRankInfo", 
    "CONST_CONTAINER", 
    "Division", 
    "GameSeason", 
    "PostBattleRankInfo", 
    "R", 
    "RANKEDBATTLES_ALIASES", 
    "Rank", 
    "RankChangeStates", 
    "RankData", 
    "RankProgress", 
    "RankState", 
    "RankStatus", 
    "RankStep", 
    "RankTypes", 
    "RankedAlertData", 
    "RankedCycle", 
    "RankedDossier", 
    "RankedSeason", 
    "ShieldStatus", 
    "TOOLTIPS_CONSTANTS", 
    "ZERO_DIVISION_ID", 
    "ZERO_RANK_ID", 
    "backport", 
    "first", 
    "namedtuple", 
    "operator", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.AlertData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_PERIOD_TYPES_PRIME_ALERT", 
    "_PERIOD_TYPES_WITH_BUTTON", 
    "_RES_REASON_ROOT", 
    "_RES_ROOT", 
    "_getAlertLabel", 
    "_getAlertLabelParams", 
    "_getTooltip", 
    "additionalText", 
    "alertIcon", 
    "asDict", 
    "bgVisible", 
    "buttonIcon", 
    "buttonLabel", 
    "buttonTooltip", 
    "buttonVisible", 
    "construct", 
    "constructForVehicle", 
    "isSimpleTooltip", 
    "packCallbacks", 
    "popoverAlias", 
    "shadowFilterVisible", 
    "state", 
    "statusText", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.AlertData._getAlertLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, periodInfo, serverShortName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.AlertData"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.AlertData._getAlertLabelParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, periodInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.AlertData"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.AlertData._getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, periodInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.AlertData"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.AlertData.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.AlertData"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.AlertData.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, periodInfo, serverShortName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.AlertData"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.AlertData.constructForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.AlertData"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.ranked_battles.ranked_models.AlertData.packCallbacks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.AlertData"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.ranked_battles.ranked_models.BattleRankInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

BattleRankInfo(level, division, isGroup)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "division", 
    "isGroup", 
    "level"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.BattleRankInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.BattleRankInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.BattleRankInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new BattleRankInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.BattleRankInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.BattleRankInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new BattleRankInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.BattleRankInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.BattleRankInfo.division

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_models.BattleRankInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.BattleRankInfo.isGroup

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_models.BattleRankInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.BattleRankInfo.level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_models.BattleRankInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.CONST_CONTAINER"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.CONST_CONTAINER"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.CONST_CONTAINER"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.CONST_CONTAINER"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.CONST_CONTAINER"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.CONST_CONTAINER"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Division

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_Division__currentRank", 
    "_Division__divisionID", 
    "_Division__isFinal", 
    "_Division__isPostQualification", 
    "_Division__isQualification", 
    "_Division__rankIDs", 
    "firstRank", 
    "getID", 
    "getRankUserId", 
    "getRankUserName", 
    "getRanksIDs", 
    "getUserID", 
    "getUserName", 
    "isCompleted", 
    "isCurrent", 
    "isFinal", 
    "isPostQualification", 
    "isQualification", 
    "isUnlocked", 
    "lastRank"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Division.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Division"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Division.getRankUserId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Division"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Division.getRankUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Division"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Division.getRanksIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Division"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Division.getUserID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Division"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Division.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Division"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Division.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Division"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Division.isCurrent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Division"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Division.isFinal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Division"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Division.isPostQualification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Division"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Division.isQualification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Division"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Division.isUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Division"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.GameSeason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_buildCycle", 
    "_buildCycles", 
    "getAllCycles", 
    "getCycleEndDate", 
    "getCycleID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getCycleStartDate", 
    "getEndDate", 
    "getFirstCycleInfo", 
    "getLastActiveCycleID", 
    "getLastActiveCycleInfo", 
    "getLastCycleInfo", 
    "getNextByTimeCycle", 
    "getNextCycleInfo", 
    "getNumber", 
    "getPassedCyclesNumber", 
    "getPreannounceStartDate", 
    "getSeasonID", 
    "getStartDate", 
    "getUserName", 
    "hasActiveCycle", 
    "hasTentativeDates", 
    "isLastCycle", 
    "isSingleCycleSeason"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.GameSeason._buildCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, status, start, end, number, announceOnly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.GameSeason"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.GameSeason._buildCycles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.GameSeason"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.GameSeason.getAllCycles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.GameSeason"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.GameSeason.getCycleEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.GameSeason"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.GameSeason.getCycleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.GameSeason"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.GameSeason.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.GameSeason"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.GameSeason.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.GameSeason"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.GameSeason.getCycleStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.GameSeason"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.GameSeason.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.GameSeason"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.GameSeason.getFirstCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.GameSeason"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.GameSeason.getLastActiveCycleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, now)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.GameSeason"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.GameSeason.getLastActiveCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, now)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.GameSeason"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.GameSeason.getLastCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.GameSeason"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.GameSeason.getNextByTimeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, now)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.GameSeason"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.GameSeason.getNextCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.GameSeason"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.GameSeason.getNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.GameSeason"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.GameSeason.getPassedCyclesNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.GameSeason"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.GameSeason.getPreannounceStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.GameSeason"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.GameSeason.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.GameSeason"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.GameSeason.getStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.GameSeason"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.GameSeason.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.GameSeason"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.GameSeason.hasActiveCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, now)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.GameSeason"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.GameSeason.hasTentativeDates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.GameSeason"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.GameSeason.isLastCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.GameSeason"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.GameSeason.isSingleCycleSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.GameSeason"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.PostBattleRankInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "fromDict", 
    "shieldHP", 
    "shieldState"
  ], 
  "bases": [
    "gui.ranked_battles.ranked_models.PostBattleRankInfo"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.PostBattleRankInfo.fromDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, dictWithInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.PostBattleRankInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.PostBattleRankInfo.shieldHP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_models.PostBattleRankInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.PostBattleRankInfo.shieldState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_models.PostBattleRankInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RANKEDBATTLES_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 210, 
  "attribute_names": [
    "ANIM_ACHIEVE_LADDER_POINT", 
    "ANIM_SHIELD_FULL_RENEW", 
    "ANIM_SHIELD_LOSE", 
    "ANIM_SHIELD_LOSE_FROM_FULL", 
    "ANIM_SHIELD_LOSE_STEP", 
    "ANIM_SHIELD_LOSE_STEP_FROM_FULL", 
    "ANIM_SHIELD_NOT_FULL", 
    "ANIM_SHIELD_ONE_RANK_STATES", 
    "ANIM_SHIELD_RENEW", 
    "AWARD_VIEW_DIVISION_STATE", 
    "AWARD_VIEW_LEAGUE_STATE", 
    "AWARD_VIEW_QUAL_BATTLES_STATE", 
    "AWARD_VIEW_QUAL_STATE", 
    "AWARD_VIEW_RANK_STATE", 
    "BACKGROUNDS", 
    "BACKGROUND_STATE_LOSE", 
    "BACKGROUND_STATE_NOTEFFECTIVE", 
    "BACKGROUND_STATE_TOP", 
    "BACKGROUND_STATE_TOP2", 
    "BATTLE_RESULTS_NEGATIVE_STATE", 
    "BATTLE_RESULTS_NORMAL_STATE", 
    "BATTLE_RESULTS_POSITIVE_STATE", 
    "BATTLE_RESULTS_SUB_TASK_UI", 
    "BLINK_BACKGROUND_SHOW", 
    "CURRENT", 
    "DIVISIONS_BRONZE", 
    "DIVISIONS_CLASSIFICATION", 
    "DIVISIONS_GOLD", 
    "DIVISIONS_ORDER", 
    "DIVISIONS_SILVER", 
    "DIVISION_RECEIVE_STATE", 
    "FINAL", 
    "FIRST_RANK_LOST_STATE", 
    "FIRST_RANK_REACHIVE_STATE", 
    "FIRST_RANK_RECEIVE_STATE", 
    "FUTURE", 
    "GUI_RB_INPUT_ANIMATION_01", 
    "GUI_RB_INPUT_ANIMATION_02", 
    "GUI_RB_INPUT_ANIMATION_03", 
    "GUI_RB_INPUT_RANK", 
    "GUI_RB_INPUT_RANK_BACK", 
    "GUI_RB_INPUT_RANK_MAX", 
    "GUI_RB_INPUT_RULE", 
    "LEAGUE_DECREASE_STATE", 
    "LEAGUE_IDLE_STATE", 
    "LEAGUE_INCREASE_STATE", 
    "LEAGUE_RECEIVE_STATE", 
    "LEAGUE_UPDATE_STATE", 
    "NEW_RANK_CONGRAT_STATE", 
    "NON_NEGATIVE_STANDOFFS", 
    "PAST_COMPLETED", 
    "PAST_MISSED", 
    "QUALIFICATION_REWARDS_VIEW_ALIAS", 
    "QUAL_DIVISION_FINISHED_STATE", 
    "QUAL_IDLE_STATE", 
    "RANKED_AWARD_RENDERER_ALIAS", 
    "RANKED_BATTLES_AWARD", 
    "RANKED_BATTLES_AWARD_UI", 
    "RANKED_BATTLES_BATTLE_RESULTS", 
    "RANKED_BATTLES_BATTLE_RESULTS_UI", 
    "RANKED_BATTLES_DIVISIONS_PROGRESS_UI", 
    "RANKED_BATTLES_DIVISIONS_QUALIFICATION_UI", 
    "RANKED_BATTLES_DIVISIONS_VIEW_UI", 
    "RANKED_BATTLES_INFO_ALIAS", 
    "RANKED_BATTLES_INTRO_ALIAS", 
    "RANKED_BATTLES_LEAGUES_VIEW_UI", 
    "RANKED_BATTLES_PAGE_ALIAS", 
    "RANKED_BATTLES_PAGE_SEASON_OFF_ALIAS", 
    "RANKED_BATTLES_RAITING_ALIAS", 
    "RANKED_BATTLES_RANG_REWARDS_UI", 
    "RANKED_BATTLES_REWARDS_LEAGUES_UI", 
    "RANKED_BATTLES_REWARDS_RANKS_UI", 
    "RANKED_BATTLES_REWARDS_SEASON_OFF_ALIAS", 
    "RANKED_BATTLES_REWARDS_UI", 
    "RANKED_BATTLES_REWARDS_YEAR_UI", 
    "RANKED_BATTLES_REWARD_LEAGUE_RENDERER_UI", 
    "RANKED_BATTLES_REWARD_RANK_RENDERER_UI", 
    "RANKED_BATTLES_SEASON_COMPLETE", 
    "RANKED_BATTLES_SEASON_COMPLETE_UI", 
    "RANKED_BATTLES_SEASON_GAP_VIEW_UI", 
    "RANKED_BATTLES_SHOP_ALIAS", 
    "RANKED_BATTLES_UNREACHABLE_VIEW_ALIAS", 
    "RANKED_BATTLES_UNREACHABLE_VIEW_UI", 
    "RANKED_BATTLES_VIEW_ALIAS", 
    "RANKED_BATTLES_WEB_SEASON_GAP_ALIAS", 
    "RANKED_BATTLES_YEAR_RAITING_ALIAS", 
    "RANKED_BATTLE_PRIME_TIME", 
    "RANKED_BATTLE_RESULTS_WIDGET", 
    "RANKED_BATTLE_SHOP_LANDING", 
    "RANKED_BATTLE_YEAR_RATING_LANDING", 
    "RANKED_SEASON_AWARDS_RENDERER_ALIAS", 
    "RANKED_WEB_OVERLAY", 
    "RANK_ANIMATED_STATES", 
    "RANK_IDLE_STATE", 
    "RANK_INIT_STATE", 
    "RANK_LEFT_BACK_FLASH_STATES", 
    "RANK_LOST_STATE", 
    "RANK_REACHIVE_STATE", 
    "RANK_RECEIVE_STATE", 
    "SCORE_COUNTER_CHANGE", 
    "SEASON_COMPLETE_VIEW_DIVISION_STATE", 
    "SEASON_COMPLETE_VIEW_LEAGUE_STATE", 
    "SEASON_GAP_VIEW_DIVISION_STATE", 
    "SEASON_GAP_VIEW_LEAGUE_STATE", 
    "SHIELD_ANIMATED_STATES", 
    "SHIELD_COUNTER_CHANGE_STATES", 
    "SHIELD_DISABLED", 
    "SHIELD_ENABLED", 
    "SHIELD_END_NOT_VISIBLE_STATES", 
    "SHIELD_FULL_RENEW", 
    "SHIELD_FULL_RENEW_COUNTER", 
    "SHIELD_FULL_RENEW_END", 
    "SHIELD_HUGE_SIZES", 
    "SHIELD_LOSE", 
    "SHIELD_LOSE_COUNTER", 
    "SHIELD_LOSE_END", 
    "SHIELD_LOSE_STEP", 
    "SHIELD_LOSE_STEP_COUNTER", 
    "SHIELD_LOSE_STEP_END", 
    "SHIELD_NOT_VISIBLE_STATES", 
    "SHIELD_PART_BOTTOM", 
    "SHIELD_PART_LEFT", 
    "SHIELD_PART_RIGHT", 
    "SHIELD_PART_TOP", 
    "SHIELD_RENEW", 
    "SHIELD_RENEW_COUNTER", 
    "SHIELD_RENEW_END", 
    "SHIELD_RENEW_STATES", 
    "SOUND_AWARD_DIVISION", 
    "SOUND_AWARD_LEAGUE", 
    "SOUND_AWARD_QUALIFICATION", 
    "SOUND_AWARD_QUALIFICATION_STOP", 
    "SOUND_AWARD_RANK", 
    "SOUND_DIVISION_RECEIVE", 
    "SOUND_LEAGUE_DECREASE", 
    "SOUND_LEAGUE_INCREASE", 
    "SOUND_LEAGUE_RECEIVE", 
    "SOUND_RANK_FIRST_RECEIVE", 
    "SOUND_RANK_LAST_RECEIVE", 
    "SOUND_RANK_LOST", 
    "SOUND_RANK_LOST_POST_BATTLE", 
    "SOUND_RANK_NOTHING_POST_BATTLE", 
    "SOUND_RANK_REACHIVE", 
    "SOUND_RANK_REACHIVE_POST_BATTLE", 
    "SOUND_RANK_RECEIVE", 
    "SOUND_SEASON_COMPLETE_SHOW_AWARD", 
    "SOUND_SEASON_COMPLETE_SHOW_BTN", 
    "SOUND_SEASON_COMPLETE_SHOW_DIVISION", 
    "SOUND_SEASON_COMPLETE_SHOW_LEAGUE", 
    "SOUND_SEASON_COMPLETE_SHOW_RIBBON", 
    "SOUND_SHIELD_FULL_RENEW", 
    "SOUND_SHIELD_FULL_RENEW_POST_BATTLE", 
    "SOUND_SHIELD_LOSE", 
    "SOUND_SHIELD_LOSE_POST_BATTLE", 
    "SOUND_SHIELD_LOSE_STEP", 
    "SOUND_SHIELD_LOSE_STEP_POST_BATTLE", 
    "SOUND_SHIELD_RENEW", 
    "SOUND_SHIELD_RENEW_POST_BATTLE", 
    "SOUND_STEP_BONUS_POST_BATTLE", 
    "SOUND_STEP_BONUS_SHORT_POST_BATTLE", 
    "SOUND_STEP_LOST", 
    "SOUND_STEP_LOST_POST_BATTLE", 
    "SOUND_STEP_LOST_SHORT", 
    "SOUND_STEP_LOST_SHORT_POST_BATTLE", 
    "SOUND_STEP_RECEIVE", 
    "SOUND_STEP_RECEIVE_POST_BATTLE", 
    "SOUND_STEP_RECEIVE_SHORT", 
    "SOUND_STEP_RECEIVE_SHORT_POST_BATTLE", 
    "SOUND_WIDGET_OVER", 
    "STANDOFF_DOT", 
    "STANDOFF_INVISIBLE", 
    "STANDOFF_MINUS", 
    "STANDOFF_MINUS_BLIND", 
    "STANDOFF_PLUS", 
    "STANDOFF_PLUS_2", 
    "STANDOFF_RPOTECTED", 
    "STEP_JUST_LOST_SHORT_STATE", 
    "STEP_JUST_LOST_STATE", 
    "STEP_JUST_RECEIVED_BONUS_STATE", 
    "STEP_JUST_RECEIVED_SHORT_BONUS_STATE", 
    "STEP_JUST_RECEIVED_SHORT_STATE", 
    "STEP_JUST_RECEIVED_STATE", 
    "STEP_LOST_BLINK_STATE", 
    "STEP_NOT_ANIMATED_STATES", 
    "STEP_NOT_RECEIVED_STATE", 
    "STEP_NOT_RECEIVED_STATES", 
    "STEP_RECEIVED_BLINK_BONUS_STATE", 
    "STEP_RECEIVED_BLINK_STATE", 
    "STEP_RECEIVED_BONUS_STATE", 
    "STEP_RECEIVED_POSITIVE_STATE", 
    "STEP_RECEIVED_STATE", 
    "STEP_RECEIVED_STATES", 
    "STEP_VALUE_EARN", 
    "STEP_VALUE_LOSE", 
    "STEP_VALUE_NO_CHANGE", 
    "SUBTASK_STATE_DIVISION", 
    "SUBTASK_STATE_LEAGUE", 
    "SUBTASK_STATE_RANK", 
    "SUBTASK_STATE_RANK_LOST", 
    "SUBTASK_STATE_STAGE", 
    "VEH_RANK_RECEIVE_STATE", 
    "WIDGET_BIG", 
    "WIDGET_HUGE", 
    "WIDGET_MEDIUM", 
    "WIDGET_SIZES", 
    "WIDGET_SMALL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Rank

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_ICON_SIZES", 
    "getAchievedStepsCount", 
    "getDivision", 
    "getDivisionUserName", 
    "getID", 
    "getIcon", 
    "getProgress", 
    "getQuest", 
    "getQuests", 
    "getShieldStatus", 
    "getState", 
    "getStepsCountToAchieve", 
    "getType", 
    "getUserName", 
    "isAcquired", 
    "isCurrent", 
    "isFinal", 
    "isFirstInDivision", 
    "isInitial", 
    "isInitialForNextDivision", 
    "isLastInDivision", 
    "isLost", 
    "isNewForPlayer", 
    "isQualification", 
    "isRewardClaimed", 
    "isUnburnable", 
    "isVisualUnburnable"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Rank.getAchievedStepsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Rank"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Rank.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Rank"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Rank.getDivisionUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Rank"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Rank.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Rank"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Rank.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Rank"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Rank.getProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Rank"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Rank.getQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Rank"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.ranked_battles.ranked_models.Rank.getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Rank"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.ranked_battles.ranked_models.Rank.getShieldStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Rank"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Rank.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Rank"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Rank.getStepsCountToAchieve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Rank"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Rank.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Rank"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Rank.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Rank"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Rank.isAcquired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Rank"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Rank.isCurrent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Rank"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Rank.isFinal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Rank"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Rank.isFirstInDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Rank"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Rank.isInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Rank"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Rank.isInitialForNextDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Rank"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Rank.isLastInDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Rank"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Rank.isLost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Rank"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Rank.isNewForPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Rank"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Rank.isQualification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Rank"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Rank.isRewardClaimed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Rank"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### gui.ranked_battles.ranked_models.Rank.isUnburnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Rank"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.Rank.isVisualUnburnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.Rank"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankChangeStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BONUS_STEPS_EARNED", 
    "BONUS_STEP_EARNED", 
    "DIVISION_EARNED", 
    "LEAGUE_EARNED", 
    "NOTHING_CHANGED", 
    "QUAL_EARNED", 
    "QUAL_UNBURN_EARNED", 
    "RANK_EARNED", 
    "RANK_LOST", 
    "RANK_SHIELD_PROTECTED", 
    "RANK_UNBURN_PROTECTED", 
    "STEPS_EARNED", 
    "STEP_EARNED", 
    "STEP_LOST"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

RankData(rank, steps)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "rank", 
    "steps"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.RankData"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new RankData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.RankData"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new RankData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.RankData"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankData.rank

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_models.RankData"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankData.steps

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_models.RankData"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankProgress

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getAcquiredSteps", 
    "getBonusSteps", 
    "getSteps"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankProgress.getAcquiredSteps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.RankProgress"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankProgress.getBonusSteps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.RankProgress"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankProgress.getSteps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.RankProgress"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ACQUIRED", 
    "BONUS", 
    "CURRENT", 
    "LOST", 
    "NEW_FOR_PLAYER", 
    "NOT_ACQUIRED", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ACHIEVED", 
    "LOST", 
    "NOT_ACHIEVED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankStep

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "getID", 
    "getState", 
    "isAcquired", 
    "isBonus", 
    "isCurrent", 
    "isLost", 
    "isNewForPlayer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankStep.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.RankStep"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankStep.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.RankStep"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankStep.isAcquired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.RankStep"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankStep.isBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.RankStep"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankStep.isCurrent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.RankStep"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankStep.isLost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.RankStep"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankStep.isNewForPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.RankStep"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ACCOUNT", 
    "VEHICLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankedAlertData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_RES_REASON_ROOT", 
    "_RES_ROOT", 
    "_getTooltip"
  ], 
  "bases": [
    "gui.periodic_battles.models.AlertData"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankedAlertData._RES_REASON_ROOT

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.RankedAlertData"
}

**Additional Topics:** Battle Modes and Scenarios, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankedAlertData._RES_ROOT

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.RankedAlertData"
}

**Additional Topics:** Battle Modes and Scenarios, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankedAlertData._getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.RankedAlertData"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankedCycle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getUserName"
  ], 
  "bases": [
    "gui.ranked_battles.ranked_models.RankedCycle"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankedCycle.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.RankedCycle"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankedDossier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "defaults"
  ], 
  "bases": [
    "gui.ranked_battles.ranked_models.RankedDossier"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankedDossier.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.RankedDossier"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankedSeason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_buildCycle", 
    "getUserName"
  ], 
  "bases": [
    "season_common.GameSeason"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankedSeason._buildCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, status, start, end, number, announceOnly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.RankedSeason"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.RankedSeason.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.RankedSeason"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.ShieldStatus

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ShieldStatus(prevHP, hp, maxHP, shieldState, newShieldState)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "hp", 
    "maxHP", 
    "newShieldState", 
    "prevHP", 
    "shieldState"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.ShieldStatus._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.ShieldStatus"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.ShieldStatus._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ShieldStatus object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.ShieldStatus"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.ShieldStatus._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ShieldStatus object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_models.ShieldStatus"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.ShieldStatus.hp

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_models.ShieldStatus"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.ShieldStatus.maxHP

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_models.ShieldStatus"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.ShieldStatus.newShieldState

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_models.ShieldStatus"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.ShieldStatus.prevHP

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_models.ShieldStatus"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.ShieldStatus.shieldState

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_models.ShieldStatus"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.ZERO_DIVISION_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.ZERO_RANK_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_models.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- gui.ranked_battles.ranked_models.RANKEDBATTLES_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_models.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_models.RankProgress - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_models.RankProgress - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.RankProgress.getAcquiredSteps (Runtime class dictionary)
- gui.ranked_battles.ranked_models.RankProgress - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.RankProgress.getBonusSteps (Runtime class dictionary)
- gui.ranked_battles.ranked_models.RankProgress - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.RankProgress.getSteps (Runtime class dictionary)
- gui.ranked_battles.ranked_models.RankStep - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_models.RankStep - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.RankStep.isBonus (Runtime class dictionary)
- gui.ranked_battles.ranked_models.RankStep - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.RankStep.getState (Runtime class dictionary)
- gui.ranked_battles.ranked_models.RankStep - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.RankStep.isNewForPlayer (Runtime class dictionary)
- gui.ranked_battles.ranked_models.RankStep - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.RankStep.isLost (Runtime class dictionary)
- gui.ranked_battles.ranked_models.RankStep - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.RankStep.getID (Runtime class dictionary)
- gui.ranked_battles.ranked_models.RankStep - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.RankStep.isAcquired (Runtime class dictionary)
- gui.ranked_battles.ranked_models.RankStep - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.RankStep.isCurrent (Runtime class dictionary)
- gui.ranked_battles.ranked_models.PostBattleRankInfo - **INHERITS** -> gui.ranked_battles.ranked_models.PostBattleRankInfo (Runtime class __bases__)
- gui.ranked_battles.ranked_models.PostBattleRankInfo - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_models.PostBattleRankInfo.shieldState (Runtime property descriptor)
- gui.ranked_battles.ranked_models.PostBattleRankInfo - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.PostBattleRankInfo.fromDict (Runtime class dictionary)
- gui.ranked_battles.ranked_models.PostBattleRankInfo - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_models.PostBattleRankInfo.shieldHP (Runtime property descriptor)
- gui.ranked_battles.ranked_models.RankedSeason - **INHERITS** -> season_common.GameSeason (Runtime class __bases__)
- gui.ranked_battles.ranked_models.RankedSeason - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.RankedSeason._buildCycle (Runtime class dictionary)
- gui.ranked_battles.ranked_models.RankedSeason - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.RankedSeason.getUserName (Runtime class dictionary)
- gui.ranked_battles.ranked_models - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.ranked_battles.ranked_models.RankedCycle - **INHERITS** -> gui.ranked_battles.ranked_models.RankedCycle (Runtime class __bases__)
- gui.ranked_battles.ranked_models.RankedCycle - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.RankedCycle.getUserName (Runtime class dictionary)
- gui.ranked_battles.ranked_models.RankedAlertData - **INHERITS** -> gui.periodic_battles.models.AlertData (Runtime class __bases__)
- gui.ranked_battles.ranked_models.RankedAlertData - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.RankedAlertData._getTooltip (Runtime class dictionary)
- gui.ranked_battles.ranked_models.RankedAlertData - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.RankedAlertData._RES_ROOT (Runtime class dictionary)
- gui.ranked_battles.ranked_models.RankedAlertData - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.RankedAlertData._RES_REASON_ROOT (Runtime class dictionary)
- gui.ranked_battles.ranked_models - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.ranked_battles.ranked_models.RankStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.ranked_battles.ranked_models.Division - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_models.Division - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Division.isCompleted (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Division - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Division.getRanksIDs (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Division - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Division.getID (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Division - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Division.isCurrent (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Division - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Division.getRankUserName (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Division - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Division.getUserName (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Division - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Division.getRankUserId (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Division - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Division.isFinal (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Division - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Division.getUserID (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Division - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Division.isQualification (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Division - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Division.isUnlocked (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Division - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Division.isPostQualification (Runtime class dictionary)
- gui.ranked_battles.ranked_models.RankData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.ranked_battles.ranked_models.RankData - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.RankData._make (Runtime class dictionary)
- gui.ranked_battles.ranked_models.RankData - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_models.RankData.rank (Runtime property descriptor)
- gui.ranked_battles.ranked_models.RankData - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.RankData._replace (Runtime class dictionary)
- gui.ranked_battles.ranked_models.RankData - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.RankData._asdict (Runtime class dictionary)
- gui.ranked_battles.ranked_models.RankData - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_models.RankData.steps (Runtime property descriptor)
- gui.ranked_battles.ranked_models.AlertData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_models.AlertData - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.AlertData.asDict (Runtime class dictionary)
- gui.ranked_battles.ranked_models.AlertData - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.AlertData._getAlertLabelParams (Runtime class dictionary)
- gui.ranked_battles.ranked_models.AlertData - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.AlertData._getTooltip (Runtime class dictionary)
- gui.ranked_battles.ranked_models.AlertData - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.AlertData._getAlertLabel (Runtime class dictionary)
- gui.ranked_battles.ranked_models.AlertData - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.AlertData.construct (Runtime class dictionary)
- gui.ranked_battles.ranked_models.AlertData - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.AlertData.constructForVehicle (Runtime class dictionary)
- gui.ranked_battles.ranked_models.AlertData - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.AlertData.packCallbacks (Runtime class dictionary)
- gui.ranked_battles.ranked_models.RankTypes - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.ranked_battles.ranked_models.ShieldStatus - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.ranked_battles.ranked_models.ShieldStatus - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.ShieldStatus._make (Runtime class dictionary)
- gui.ranked_battles.ranked_models.ShieldStatus - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_models.ShieldStatus.prevHP (Runtime property descriptor)
- gui.ranked_battles.ranked_models.ShieldStatus - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_models.ShieldStatus.hp (Runtime property descriptor)
- gui.ranked_battles.ranked_models.ShieldStatus - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.ShieldStatus._replace (Runtime class dictionary)
- gui.ranked_battles.ranked_models.ShieldStatus - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.ShieldStatus._asdict (Runtime class dictionary)
- gui.ranked_battles.ranked_models.ShieldStatus - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_models.ShieldStatus.maxHP (Runtime property descriptor)
- gui.ranked_battles.ranked_models.ShieldStatus - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_models.ShieldStatus.shieldState (Runtime property descriptor)
- gui.ranked_battles.ranked_models.ShieldStatus - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_models.ShieldStatus.newShieldState (Runtime property descriptor)
- gui.ranked_battles.ranked_models.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_models.CONST_CONTAINER - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.ranked_battles.ranked_models.CONST_CONTAINER - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.ranked_battles.ranked_models.CONST_CONTAINER - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.ranked_battles.ranked_models.CONST_CONTAINER - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.ranked_battles.ranked_models.CONST_CONTAINER - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.ranked_battles.ranked_models.CONST_CONTAINER - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.ranked_battles.ranked_models.GameSeason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_models.GameSeason - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.GameSeason.getLastActiveCycleInfo (Runtime class dictionary)
- gui.ranked_battles.ranked_models.GameSeason - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.GameSeason.getEndDate (Runtime class dictionary)
- gui.ranked_battles.ranked_models.GameSeason - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.GameSeason.getCycleEndDate (Runtime class dictionary)
- gui.ranked_battles.ranked_models.GameSeason - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.GameSeason.getCycleID (Runtime class dictionary)
- gui.ranked_battles.ranked_models.GameSeason - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.GameSeason.getSeasonID (Runtime class dictionary)
- gui.ranked_battles.ranked_models.GameSeason - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.GameSeason.getAllCycles (Runtime class dictionary)
- gui.ranked_battles.ranked_models.GameSeason - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.GameSeason.getCycleStartDate (Runtime class dictionary)
- gui.ranked_battles.ranked_models.GameSeason - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.GameSeason._buildCycles (Runtime class dictionary)
- gui.ranked_battles.ranked_models.GameSeason - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.GameSeason.getUserName (Runtime class dictionary)
- gui.ranked_battles.ranked_models.GameSeason - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.GameSeason.getCycleInfo (Runtime class dictionary)
- gui.ranked_battles.ranked_models.GameSeason - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.GameSeason.getPassedCyclesNumber (Runtime class dictionary)
- gui.ranked_battles.ranked_models.GameSeason - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.GameSeason.hasTentativeDates (Runtime class dictionary)
- gui.ranked_battles.ranked_models.GameSeason - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.GameSeason.getPreannounceStartDate (Runtime class dictionary)
- gui.ranked_battles.ranked_models.GameSeason - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.GameSeason.getNumber (Runtime class dictionary)
- gui.ranked_battles.ranked_models.GameSeason - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.GameSeason.isLastCycle (Runtime class dictionary)
- gui.ranked_battles.ranked_models.GameSeason - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.GameSeason._buildCycle (Runtime class dictionary)
- gui.ranked_battles.ranked_models.GameSeason - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.GameSeason.getCycleOrdinalNumber (Runtime class dictionary)
- gui.ranked_battles.ranked_models.GameSeason - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.GameSeason.getStartDate (Runtime class dictionary)
- gui.ranked_battles.ranked_models.GameSeason - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.GameSeason.getFirstCycleInfo (Runtime class dictionary)
- gui.ranked_battles.ranked_models.GameSeason - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.GameSeason.getNextCycleInfo (Runtime class dictionary)
- gui.ranked_battles.ranked_models.GameSeason - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.GameSeason.isSingleCycleSeason (Runtime class dictionary)
- gui.ranked_battles.ranked_models.GameSeason - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.GameSeason.getNextByTimeCycle (Runtime class dictionary)
- gui.ranked_battles.ranked_models.GameSeason - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.GameSeason.hasActiveCycle (Runtime class dictionary)
- gui.ranked_battles.ranked_models.GameSeason - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.GameSeason.getLastActiveCycleID (Runtime class dictionary)
- gui.ranked_battles.ranked_models.GameSeason - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.GameSeason.getLastCycleInfo (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Rank - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_models.Rank - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Rank.getAchievedStepsCount (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Rank - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Rank.getState (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Rank - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Rank.isNewForPlayer (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Rank - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Rank.isLastInDivision (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Rank - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Rank.getType (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Rank - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Rank.isUnburnable (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Rank - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Rank.isInitialForNextDivision (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Rank - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Rank.getQuest (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Rank - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Rank.getID (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Rank - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Rank.isCurrent (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Rank - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Rank.isInitial (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Rank - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Rank.isFirstInDivision (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Rank - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Rank.getShieldStatus (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Rank - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Rank.isFinal (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Rank - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Rank.getIcon (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Rank - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Rank.isQualification (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Rank - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Rank.getDivision (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Rank - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Rank.isRewardClaimed (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Rank - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Rank.isLost (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Rank - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Rank.isAcquired (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Rank - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Rank.getQuests (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Rank - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Rank.getDivisionUserName (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Rank - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Rank.getProgress (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Rank - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Rank.isVisualUnburnable (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Rank - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Rank.getUserName (Runtime class dictionary)
- gui.ranked_battles.ranked_models.Rank - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.Rank.getStepsCountToAchieve (Runtime class dictionary)
- gui.ranked_battles.ranked_models.RankedDossier - **INHERITS** -> gui.ranked_battles.ranked_models.RankedDossier (Runtime class __bases__)
- gui.ranked_battles.ranked_models.RankedDossier - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.RankedDossier.defaults (Runtime class dictionary)
- gui.ranked_battles.ranked_models.BattleRankInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.ranked_battles.ranked_models.BattleRankInfo - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_models.BattleRankInfo.division (Runtime property descriptor)
- gui.ranked_battles.ranked_models.BattleRankInfo - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_models.BattleRankInfo.level (Runtime property descriptor)
- gui.ranked_battles.ranked_models.BattleRankInfo - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.BattleRankInfo._make (Runtime class dictionary)
- gui.ranked_battles.ranked_models.BattleRankInfo - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_models.BattleRankInfo.isGroup (Runtime property descriptor)
- gui.ranked_battles.ranked_models.BattleRankInfo - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.BattleRankInfo._replace (Runtime class dictionary)
- gui.ranked_battles.ranked_models.BattleRankInfo - **DECLARES_METHOD** -> gui.ranked_battles.ranked_models.BattleRankInfo._asdict (Runtime class dictionary)
- gui.ranked_battles.ranked_models - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.ranked_battles.ranked_models.RankState - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.ranked_battles.ranked_models.RankChangeStates - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)