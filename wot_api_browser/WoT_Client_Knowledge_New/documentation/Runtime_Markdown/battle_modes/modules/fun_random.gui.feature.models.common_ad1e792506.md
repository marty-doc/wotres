# fun_random.gui.feature.models.common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/fun_random.gui.feature.models.common
- **Objects:** 56
- **Updated:** 2026-12-02 10:59:24

## Objects

### fun_random.gui.feature.models.common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/feature/models/common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "FunAssetPacksMixin", 
    "FunPeriodInfo", 
    "FunRandomSeason", 
    "FunSubModesStatus", 
    "GameSeason", 
    "PeriodInfo", 
    "R", 
    "ReprInjector", 
    "absolute_import", 
    "backport"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.FunAssetPacksMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getModeAssetsConfiguration", 
    "getModeAssetsPointer", 
    "getModeDetailedUserName", 
    "getModeIconsResRoot", 
    "getModeLocalsResRoot", 
    "getModeNameKwargs", 
    "getModeUserName", 
    "getPrebattleConditionIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.FunAssetPacksMixin.getModeAssetsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.FunAssetPacksMixin"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, XML and Game Configuration

### fun_random.gui.feature.models.common.FunAssetPacksMixin.getModeAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.FunAssetPacksMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.FunAssetPacksMixin.getModeDetailedUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.FunAssetPacksMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.FunAssetPacksMixin.getModeIconsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.FunAssetPacksMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.FunAssetPacksMixin.getModeLocalsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.FunAssetPacksMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.FunAssetPacksMixin.getModeNameKwargs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.FunAssetPacksMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.FunAssetPacksMixin.getModeUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.FunAssetPacksMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.FunAssetPacksMixin.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.FunAssetPacksMixin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.FunPeriodInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getVO"
  ], 
  "bases": [
    "gui.periodic_battles.models.PeriodInfo", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.FunPeriodInfo.getVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.FunPeriodInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.FunRandomSeason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getUserName"
  ], 
  "bases": [
    "season_common.GameSeason"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.FunRandomSeason.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.FunRandomSeason"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.FunSubModesStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "endTime", 
    "primeDelta", 
    "rightBorder", 
    "state"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.GameSeason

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

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.GameSeason._buildCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, status, start, end, number, announceOnly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.GameSeason"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.GameSeason._buildCycles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.GameSeason"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.GameSeason.getAllCycles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.GameSeason"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.GameSeason.getCycleEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.GameSeason"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.GameSeason.getCycleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.GameSeason"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.GameSeason.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.GameSeason"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.GameSeason.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.GameSeason"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.GameSeason.getCycleStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.GameSeason"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.GameSeason.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.GameSeason"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.GameSeason.getFirstCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.GameSeason"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.GameSeason.getLastActiveCycleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, now)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.GameSeason"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.GameSeason.getLastActiveCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, now)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.GameSeason"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.GameSeason.getLastCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.GameSeason"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.GameSeason.getNextByTimeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, now)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.GameSeason"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.GameSeason.getNextCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.GameSeason"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.GameSeason.getNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.GameSeason"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.GameSeason.getPassedCyclesNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.GameSeason"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.GameSeason.getPreannounceStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.GameSeason"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.GameSeason.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.GameSeason"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.GameSeason.getStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.GameSeason"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.GameSeason.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.GameSeason"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.GameSeason.hasActiveCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, now)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.GameSeason"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.GameSeason.hasTentativeDates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.GameSeason"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.GameSeason.isLastCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.GameSeason"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.GameSeason.isSingleCycleSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.GameSeason"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.PeriodInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_PeriodInfo__addBorderTechName", 
    "_PeriodInfo__buildDates", 
    "_PeriodInfo__buildDeltas", 
    "_PeriodInfo__buildNames", 
    "borders", 
    "cycleBorderLeft", 
    "cycleBorderRight", 
    "defaultDeltaFormatter", 
    "getVO", 
    "leftCycleBorder", 
    "leftSeasonBorder", 
    "now", 
    "periodType", 
    "primeDelta", 
    "rightCycleBorder", 
    "rightSeasonBorder", 
    "seasonBorderLeft", 
    "seasonBorderRight"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.PeriodInfo._PeriodInfo__addBorderTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, border, techName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.PeriodInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.PeriodInfo._PeriodInfo__buildDates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, timeFormatter, dateFormatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.PeriodInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.PeriodInfo._PeriodInfo__buildDeltas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, deltaFormatter, bordersDeltas)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.PeriodInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.PeriodInfo._PeriodInfo__buildNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.PeriodInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.PeriodInfo.defaultDeltaFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (resRoot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.PeriodInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.PeriodInfo.getVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.PeriodInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.PeriodInfo.leftCycleBorder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cycle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.PeriodInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.PeriodInfo.leftSeasonBorder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.PeriodInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.PeriodInfo.rightCycleBorder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cycle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.PeriodInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.PeriodInfo.rightSeasonBorder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.PeriodInfo"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### fun_random.gui.feature.models.common.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.feature.models.common.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.models.common.ReprInjector"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- fun_random.gui.feature.models.common.FunPeriodInfo - **INHERITS** -> gui.periodic_battles.models.PeriodInfo (Runtime class __bases__)
- fun_random.gui.feature.models.common.FunPeriodInfo - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.feature.models.common.FunPeriodInfo - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.FunPeriodInfo.getVO (Runtime class dictionary)
- fun_random.gui.feature.models.common.FunRandomSeason - **INHERITS** -> season_common.GameSeason (Runtime class __bases__)
- fun_random.gui.feature.models.common.FunRandomSeason - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.FunRandomSeason.getUserName (Runtime class dictionary)
- fun_random.gui.feature.models.common.GameSeason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.models.common.GameSeason - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.GameSeason.getLastActiveCycleInfo (Runtime class dictionary)
- fun_random.gui.feature.models.common.GameSeason - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.GameSeason.getEndDate (Runtime class dictionary)
- fun_random.gui.feature.models.common.GameSeason - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.GameSeason.getCycleEndDate (Runtime class dictionary)
- fun_random.gui.feature.models.common.GameSeason - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.GameSeason.getCycleID (Runtime class dictionary)
- fun_random.gui.feature.models.common.GameSeason - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.GameSeason.getSeasonID (Runtime class dictionary)
- fun_random.gui.feature.models.common.GameSeason - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.GameSeason.getAllCycles (Runtime class dictionary)
- fun_random.gui.feature.models.common.GameSeason - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.GameSeason.getCycleStartDate (Runtime class dictionary)
- fun_random.gui.feature.models.common.GameSeason - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.GameSeason._buildCycles (Runtime class dictionary)
- fun_random.gui.feature.models.common.GameSeason - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.GameSeason.getUserName (Runtime class dictionary)
- fun_random.gui.feature.models.common.GameSeason - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.GameSeason.getCycleInfo (Runtime class dictionary)
- fun_random.gui.feature.models.common.GameSeason - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.GameSeason.getPassedCyclesNumber (Runtime class dictionary)
- fun_random.gui.feature.models.common.GameSeason - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.GameSeason.hasTentativeDates (Runtime class dictionary)
- fun_random.gui.feature.models.common.GameSeason - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.GameSeason.getPreannounceStartDate (Runtime class dictionary)
- fun_random.gui.feature.models.common.GameSeason - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.GameSeason.getNumber (Runtime class dictionary)
- fun_random.gui.feature.models.common.GameSeason - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.GameSeason.isLastCycle (Runtime class dictionary)
- fun_random.gui.feature.models.common.GameSeason - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.GameSeason._buildCycle (Runtime class dictionary)
- fun_random.gui.feature.models.common.GameSeason - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.GameSeason.getCycleOrdinalNumber (Runtime class dictionary)
- fun_random.gui.feature.models.common.GameSeason - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.GameSeason.getStartDate (Runtime class dictionary)
- fun_random.gui.feature.models.common.GameSeason - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.GameSeason.getFirstCycleInfo (Runtime class dictionary)
- fun_random.gui.feature.models.common.GameSeason - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.GameSeason.getNextCycleInfo (Runtime class dictionary)
- fun_random.gui.feature.models.common.GameSeason - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.GameSeason.isSingleCycleSeason (Runtime class dictionary)
- fun_random.gui.feature.models.common.GameSeason - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.GameSeason.getNextByTimeCycle (Runtime class dictionary)
- fun_random.gui.feature.models.common.GameSeason - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.GameSeason.hasActiveCycle (Runtime class dictionary)
- fun_random.gui.feature.models.common.GameSeason - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.GameSeason.getLastActiveCycleID (Runtime class dictionary)
- fun_random.gui.feature.models.common.GameSeason - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.GameSeason.getLastCycleInfo (Runtime class dictionary)
- fun_random.gui.feature.models.common.PeriodInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.models.common.PeriodInfo - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.PeriodInfo.leftCycleBorder (Runtime class dictionary)
- fun_random.gui.feature.models.common.PeriodInfo - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.PeriodInfo._PeriodInfo__buildDeltas (Runtime class dictionary)
- fun_random.gui.feature.models.common.PeriodInfo - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.PeriodInfo.getVO (Runtime class dictionary)
- fun_random.gui.feature.models.common.PeriodInfo - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.PeriodInfo.rightCycleBorder (Runtime class dictionary)
- fun_random.gui.feature.models.common.PeriodInfo - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.PeriodInfo.rightSeasonBorder (Runtime class dictionary)
- fun_random.gui.feature.models.common.PeriodInfo - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.PeriodInfo._PeriodInfo__addBorderTechName (Runtime class dictionary)
- fun_random.gui.feature.models.common.PeriodInfo - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.PeriodInfo._PeriodInfo__buildDates (Runtime class dictionary)
- fun_random.gui.feature.models.common.PeriodInfo - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.PeriodInfo.leftSeasonBorder (Runtime class dictionary)
- fun_random.gui.feature.models.common.PeriodInfo - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.PeriodInfo._PeriodInfo__buildNames (Runtime class dictionary)
- fun_random.gui.feature.models.common.PeriodInfo - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.PeriodInfo.defaultDeltaFormatter (Runtime class dictionary)
- fun_random.gui.feature.models.common.FunSubModesStatus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.models.common.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.models.common.ReprInjector - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.ReprInjector.simple (Runtime class dictionary)
- fun_random.gui.feature.models.common.ReprInjector - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.ReprInjector.withParent (Runtime class dictionary)
- fun_random.gui.feature.models.common - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- fun_random.gui.feature.models.common.FunAssetPacksMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.models.common.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.feature.models.common.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.gui.feature.models.common.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.gui.feature.models.common.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.gui.feature.models.common.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.gui.feature.models.common.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.gui.feature.models.common.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.gui.feature.models.common.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.feature.models.common.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)