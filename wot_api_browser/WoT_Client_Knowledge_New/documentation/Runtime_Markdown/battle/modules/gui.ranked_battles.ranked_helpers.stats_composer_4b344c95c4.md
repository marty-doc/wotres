# gui.ranked_battles.ranked_helpers.stats_composer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.ranked_battles.ranked_helpers.stats_composer
- **Objects:** 36
- **Updated:** 2026-12-02 11:15:57

## Objects

### gui.ranked_battles.ranked_helpers.stats_composer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/ranked_battles/ranked_helpers/stats_composer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ARCHIVE_SEASON_ID", 
    "EfficiencyStamp", 
    "IItemsCache", 
    "RankedBattlesStatsComposer", 
    "RankedDossierKeys", 
    "ZERO_DIVISION_ID", 
    "dependency", 
    "namedtuple", 
    "time", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.ARCHIVE_SEASON_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, File System and Packages, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

EfficiencyStamp(efficiency, time)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "efficiency", 
    "time"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new EfficiencyStamp object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new EfficiencyStamp object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp.efficiency

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp.time

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_RankedBattlesStatsComposer__currentSeason", 
    "_RankedBattlesStatsComposer__getSeasonDossier", 
    "_RankedBattlesStatsComposer__settings", 
    "amountBattles", 
    "amountBattlesInLeagues", 
    "amountSteps", 
    "amountStepsInLeagues", 
    "bonusBattlesCount", 
    "cachedSeasonEfficiency", 
    "clear", 
    "currentSeasonEfficiency", 
    "currentSeasonEfficiencyDiff", 
    "dailyBonusBattles", 
    "dailyBonusBattlesIncome", 
    "divisionsStats", 
    "getDivisionEfficiencyPercent", 
    "hasSettings", 
    "itemsCache", 
    "persistentBonusBattles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer._RankedBattlesStatsComposer__getSeasonDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.amountBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.amountBattlesInLeagues

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.amountSteps

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.amountStepsInLeagues

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.bonusBattlesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.cachedSeasonEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.currentSeasonEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.currentSeasonEfficiencyDiff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.dailyBonusBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.dailyBonusBattlesIncome

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.divisionsStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.getDivisionEfficiencyPercent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, divisionsID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.hasSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.persistentBonusBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.RankedDossierKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ARCHIVE", 
    "SEASON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.ZERO_DIVISION_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.stats_composer.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer._RankedBattlesStatsComposer__getSeasonDossier (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.dailyBonusBattles (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.amountStepsInLeagues (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.cachedSeasonEfficiency (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.amountBattlesInLeagues (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.amountSteps (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.divisionsStats (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.persistentBonusBattles (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.getDivisionEfficiencyPercent (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.amountBattles (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.clear (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.hasSettings (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.bonusBattlesCount (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.currentSeasonEfficiency (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.dailyBonusBattlesIncome (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.stats_composer.RankedBattlesStatsComposer.currentSeasonEfficiencyDiff (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp._replace (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp._make (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp.efficiency (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp._asdict (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.stats_composer.EfficiencyStamp.time (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers.stats_composer.RankedDossierKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.stats_composer - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache.waitForSync (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache.items (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache.update (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache.fini (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache.init (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.stats_composer.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.stats_composer - **IMPORTS** -> time (Runtime module namespace reference)