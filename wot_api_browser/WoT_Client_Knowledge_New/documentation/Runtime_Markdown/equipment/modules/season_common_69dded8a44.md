# season_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/season_common
- **Objects:** 52
- **Updated:** 2026-12-02 11:22:41

## Objects

### season_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/season_common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "Any", 
    "CycleStatus", 
    "Dict", 
    "GameSeason", 
    "GameSeasonCycle", 
    "List", 
    "Optional", 
    "absolute_import", 
    "cmp", 
    "getActiveCycleConfig", 
    "getActiveSeasonCycleID", 
    "getAllSeasonCycleInfos", 
    "getCurrentSeasonNumber", 
    "getDateFromCycleID", 
    "getDateFromSeasonID", 
    "getLastActiveSeasonID", 
    "getSeason", 
    "getSeasonCycleInfo", 
    "getSeasonData", 
    "getSeasonNumber", 
    "isWithinSeasonTime", 
    "namedtuple", 
    "time"
  ]
}

### season_common.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### season_common.CycleStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CURRENT", 
    "FUTURE", 
    "PAST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### season_common.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### season_common.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "season_common.Dict"
}

### season_common.GameSeason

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

### season_common.GameSeason._buildCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, status, start, end, number, announceOnly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason._buildCycles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getAllCycles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getCycleEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getCycleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getCycleStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getFirstCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getLastActiveCycleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, now)

**Attributes and Metadata (JSON):**

{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getLastActiveCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, now)

**Attributes and Metadata (JSON):**

{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getLastCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getNextByTimeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, now)

**Attributes and Metadata (JSON):**

{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getNextCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getPassedCyclesNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getPreannounceStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.hasActiveCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, now)

**Attributes and Metadata (JSON):**

{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.hasTentativeDates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.isLastCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeason.isSingleCycleSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "season_common.GameSeason"
}

### season_common.GameSeasonCycle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_GameSeasonCycle__compare", 
    "getEpicCycleNumber", 
    "getUserName"
  ], 
  "bases": [
    "season_common.GameSeasonCycle"
  ]
}

### season_common.GameSeasonCycle._GameSeasonCycle__compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "season_common.GameSeasonCycle"
}

### season_common.GameSeasonCycle.getEpicCycleNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "season_common.GameSeasonCycle"
}

### season_common.GameSeasonCycle.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "season_common.GameSeasonCycle"
}

### season_common.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### season_common.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "season_common.List"
}

### season_common.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### season_common.cmp

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### season_common.getActiveCycleConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (config, now)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### season_common.getActiveSeasonCycleID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (config, now)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### season_common.getAllSeasonCycleInfos

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (config, inSeasonID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### season_common.getCurrentSeasonNumber

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### season_common.getDateFromCycleID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cycleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### season_common.getDateFromSeasonID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seasonID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### season_common.getLastActiveSeasonID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (config)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### season_common.getSeason

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (config, now)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### season_common.getSeasonCycleInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (config, inCycleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### season_common.getSeasonData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (config, seasonID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### season_common.getSeasonNumber

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (config, seasonID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### season_common.isWithinSeasonTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (config, seasonID, now)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### season_common.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- season_common.CycleStatus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- season_common.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- season_common.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- season_common.List - **DECLARES_METHOD** -> season_common.List._gorg (Runtime class dictionary)
- season_common.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- season_common.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- season_common.Dict - **DECLARES_METHOD** -> season_common.Dict._gorg (Runtime class dictionary)
- season_common.GameSeasonCycle - **INHERITS** -> season_common.GameSeasonCycle (Runtime class __bases__)
- season_common.GameSeasonCycle - **DECLARES_METHOD** -> season_common.GameSeasonCycle.getEpicCycleNumber (Runtime class dictionary)
- season_common.GameSeasonCycle - **DECLARES_METHOD** -> season_common.GameSeasonCycle._GameSeasonCycle__compare (Runtime class dictionary)
- season_common.GameSeasonCycle - **DECLARES_METHOD** -> season_common.GameSeasonCycle.getUserName (Runtime class dictionary)
- season_common.GameSeason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- season_common.GameSeason - **DECLARES_METHOD** -> season_common.GameSeason.getLastActiveCycleInfo (Runtime class dictionary)
- season_common.GameSeason - **DECLARES_METHOD** -> season_common.GameSeason.getEndDate (Runtime class dictionary)
- season_common.GameSeason - **DECLARES_METHOD** -> season_common.GameSeason.getCycleEndDate (Runtime class dictionary)
- season_common.GameSeason - **DECLARES_METHOD** -> season_common.GameSeason.getCycleID (Runtime class dictionary)
- season_common.GameSeason - **DECLARES_METHOD** -> season_common.GameSeason.getSeasonID (Runtime class dictionary)
- season_common.GameSeason - **DECLARES_METHOD** -> season_common.GameSeason.getAllCycles (Runtime class dictionary)
- season_common.GameSeason - **DECLARES_METHOD** -> season_common.GameSeason.getCycleStartDate (Runtime class dictionary)
- season_common.GameSeason - **DECLARES_METHOD** -> season_common.GameSeason._buildCycles (Runtime class dictionary)
- season_common.GameSeason - **DECLARES_METHOD** -> season_common.GameSeason.getUserName (Runtime class dictionary)
- season_common.GameSeason - **DECLARES_METHOD** -> season_common.GameSeason.getCycleInfo (Runtime class dictionary)
- season_common.GameSeason - **DECLARES_METHOD** -> season_common.GameSeason.getPassedCyclesNumber (Runtime class dictionary)
- season_common.GameSeason - **DECLARES_METHOD** -> season_common.GameSeason.hasTentativeDates (Runtime class dictionary)
- season_common.GameSeason - **DECLARES_METHOD** -> season_common.GameSeason.getPreannounceStartDate (Runtime class dictionary)
- season_common.GameSeason - **DECLARES_METHOD** -> season_common.GameSeason.getNumber (Runtime class dictionary)
- season_common.GameSeason - **DECLARES_METHOD** -> season_common.GameSeason.isLastCycle (Runtime class dictionary)
- season_common.GameSeason - **DECLARES_METHOD** -> season_common.GameSeason._buildCycle (Runtime class dictionary)
- season_common.GameSeason - **DECLARES_METHOD** -> season_common.GameSeason.getCycleOrdinalNumber (Runtime class dictionary)
- season_common.GameSeason - **DECLARES_METHOD** -> season_common.GameSeason.getStartDate (Runtime class dictionary)
- season_common.GameSeason - **DECLARES_METHOD** -> season_common.GameSeason.getFirstCycleInfo (Runtime class dictionary)
- season_common.GameSeason - **DECLARES_METHOD** -> season_common.GameSeason.getNextCycleInfo (Runtime class dictionary)
- season_common.GameSeason - **DECLARES_METHOD** -> season_common.GameSeason.isSingleCycleSeason (Runtime class dictionary)
- season_common.GameSeason - **DECLARES_METHOD** -> season_common.GameSeason.getNextByTimeCycle (Runtime class dictionary)
- season_common.GameSeason - **DECLARES_METHOD** -> season_common.GameSeason.hasActiveCycle (Runtime class dictionary)
- season_common.GameSeason - **DECLARES_METHOD** -> season_common.GameSeason.getLastActiveCycleID (Runtime class dictionary)
- season_common.GameSeason - **DECLARES_METHOD** -> season_common.GameSeason.getLastCycleInfo (Runtime class dictionary)
- season_common - **IMPORTS** -> time (Runtime module namespace reference)