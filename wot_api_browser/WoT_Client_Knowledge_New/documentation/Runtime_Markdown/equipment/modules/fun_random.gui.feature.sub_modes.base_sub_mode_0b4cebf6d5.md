# fun_random.gui.feature.sub_modes.base_sub_mode

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.feature.sub_modes.base_sub_mode
- **Objects:** 350
- **Updated:** 2026-12-02 10:59:25

## Objects

### fun_random.gui.feature.sub_modes.base_sub_mode

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/feature/sub_modes/base_sub_mode.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "BATTLE_MODE_VEH_TAGS_EXCEPT_FUN", 
    "CycleStatus", 
    "Event", 
    "EventManager", 
    "FunBaseSubMode", 
    "FunEventType", 
    "FunPeriodInfo", 
    "FunRandomSeason", 
    "FunSubModeConfig", 
    "FunSubModeConfigurationProvider", 
    "FunTimersShifts", 
    "IFunSubMode", 
    "IItemsCache", 
    "ISeasonProvider", 
    "ModifiersDataProvider", 
    "Notifiable", 
    "PRE_QUEUE_RESTRICTION", 
    "PerformanceAlertInfo", 
    "R", 
    "REQ_CRITERIA", 
    "SeasonProvider", 
    "SimpleNotifier", 
    "TimerNotifier", 
    "UNIT_RESTRICTION", 
    "ValidationResult", 
    "Vehicle", 
    "absolute_import", 
    "dependency", 
    "setSubModeDefaultSettings", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.CycleStatus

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

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.FunPeriodInfo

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

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.FunPeriodInfo.getVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunPeriodInfo"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.FunRandomSeason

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

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.FunRandomSeason.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunRandomSeason"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_FunSubModeConfig__filterAllowedFields", 
    "_FunSubModeConfig__packConfigPart", 
    "defaults"
  ], 
  "bases": [
    "fun_random.helpers.server_settings._FunSubModeConfig"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration

### fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfig._FunSubModeConfig__filterAllowedFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data, allowedFields)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfig"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration

### fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfig._FunSubModeConfig__packConfigPart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, configPartCls, configPartName, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfig"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration

### fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfig.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfig"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration

### fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfigurationProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_CONFIGURATION_SCHEMA", 
    "_EMPTY_CONFIGURATION_PATH", 
    "_getRuntimeConfiguration", 
    "getConfigurationModel"
  ], 
  "bases": [
    "fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider"
  ]
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, XML and Game Configuration

### fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfigurationProvider._getRuntimeConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subMode, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfigurationProvider"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, XML and Game Configuration

### fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfigurationProvider.getConfigurationModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfigurationProvider"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, XML and Game Configuration

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "getAllSeasons", 
    "getClosestStateChangeTime", 
    "getCurrentCycleID", 
    "getCurrentCycleInfo", 
    "getCurrentOrNextActiveCycleNumber", 
    "getCurrentSeason", 
    "getEventEndTimestamp", 
    "getLeftTimeToPrimeTimesEnd", 
    "getModeSettings", 
    "getNextSeason", 
    "getPeriodInfo", 
    "getPreviousSeason", 
    "getPrimeTimeStatus", 
    "getPrimeTimes", 
    "getPrimeTimesForDay", 
    "getQuestsTimerLeft", 
    "getSeason", 
    "getSeasonsPassed", 
    "getTimer", 
    "hasAnySeason", 
    "hasAvailablePrimeTimeServers", 
    "hasConfiguredPrimeTimeServers", 
    "hasPrimeTimesLeftForCurrentCycle", 
    "hasPrimeTimesPassedForCurrentCycle", 
    "isAvailable", 
    "isBattlesPossible", 
    "isFrozen", 
    "isInPrimeTime", 
    "isNotSet", 
    "isWithinSeasonTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getAllSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getClosestStateChangeTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getCurrentCycleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getCurrentOrNextActiveCycleNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getEventEndTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getLeftTimeToPrimeTimesEnd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getNextSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getPeriodInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getPreviousSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getPrimeTimeStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getPrimeTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getPrimeTimesForDay

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getQuestsTimerLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Timers and Scheduling

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getSeasonsPassed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Timers and Scheduling

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.hasAnySeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.hasAvailablePrimeTimeServers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.hasConfiguredPrimeTimeServers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Resources and Configuration

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.hasPrimeTimesLeftForCurrentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.hasPrimeTimesPassedForCurrentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.isBattlesPossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.isInPrimeTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.isNotSet

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.isWithinSeasonTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.PRE_QUEUE_RESTRICTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BAN_IS_SET", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_NO_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MODE_IS_IN_PREANNOUNCE", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "MODE_SEASON_ENDED", 
    "QUALIFICATION_RESULTS_PROCESSING", 
    "UNDEFINED", 
    "VEHICLE_LIMITS", 
    "VEHICLE_WILL_BE_UNLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking

### fun_random.gui.feature.sub_modes.base_sub_mode.PerformanceAlertInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_DEFAULT_ALERT_GROUP", 
    "_analyzeClientSystem", 
    "performanceGroup"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.PerformanceAlertInfo._analyzeClientSystem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alertType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.PerformanceAlertInfo"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Client-Server Communication, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.PerformanceAlertInfo.performanceGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.PerformanceAlertInfo"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.R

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

**Additional Topics:** XML and Game Configuration, Battle Modes and Scenarios, User Interface, Resources and Configuration

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_ALERT_DATA_CLASS", 
    "_PERIOD_INFO_CLASS", 
    "_SeasonProvider__connectionMgr", 
    "_SeasonProvider__getNow", 
    "_SeasonProvider__getSeasonSettings", 
    "_createSeason", 
    "_getAlertBlockData", 
    "_getAllPeripheryIDs", 
    "_getHostList", 
    "_hasPrimeStatusServer", 
    "getAllSeasons", 
    "getClosestStateChangeTime", 
    "getCurrentCycleID", 
    "getCurrentCycleInfo", 
    "getCurrentOrNextActiveCycleNumber", 
    "getCurrentSeason", 
    "getEventEndTimestamp", 
    "getLeftTimeToPrimeTimesEnd", 
    "getMinNonZeroPrimeDelta", 
    "getNextSeason", 
    "getPeriodInfo", 
    "getPreviousSeason", 
    "getPrimeTimeStatus", 
    "getPrimeTimes", 
    "getPrimeTimesForDay", 
    "getQuestsTimerLeft", 
    "getSeason", 
    "getSeasonsPassed", 
    "getTimer", 
    "hasAnySeason", 
    "hasAvailablePrimeTimeServers", 
    "hasConfiguredPrimeTimeServers", 
    "hasPrimeTimesLeftForCurrentCycle", 
    "hasPrimeTimesPassedForCurrentCycle", 
    "isAvailable", 
    "isBattlesPossible", 
    "isFrozen", 
    "isInPrimeTime", 
    "isNotSet", 
    "isWithinSeasonTime"
  ], 
  "bases": [
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._ALERT_DATA_CLASS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._PERIOD_INFO_CLASS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._SeasonProvider__getNow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._SeasonProvider__getSeasonSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._createSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleInfo, seasonData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._getAlertBlockData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._getAllPeripheryIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._getHostList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._hasPrimeStatusServer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getAllSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getClosestStateChangeTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getCurrentCycleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getCurrentOrNextActiveCycleNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getEventEndTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getLeftTimeToPrimeTimesEnd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getMinNonZeroPrimeDelta

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getNextSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getPeriodInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getPreviousSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getPrimeTimeStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getPrimeTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getPrimeTimesForDay

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getQuestsTimerLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Timers and Scheduling

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getSeasonsPassed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Timers and Scheduling

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.hasAnySeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.hasAvailablePrimeTimeServers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.hasConfiguredPrimeTimeServers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Resources and Configuration

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.hasPrimeTimesLeftForCurrentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.hasPrimeTimesPassedForCurrentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.isBattlesPossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.isInPrimeTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.isNotSet

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.isWithinSeasonTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.UNIT_RESTRICTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "BAN_IS_SET", 
    "COMMANDER_VEHICLE_NOT_SELECTED", 
    "CURFEW", 
    "FORT_DISABLED", 
    "HAS_FROZEN_VEHICLES", 
    "INVALID_TOTAL_LEVEL", 
    "IS_IN_ARENA", 
    "IS_IN_IDLE", 
    "IS_IN_PRE_ARENA", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MAX_TOTAL_LEVEL", 
    "MIN_SLOTS", 
    "MIN_TOTAL_LEVEL", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "NEED_PLAYERS_SEARCH", 
    "NOT_IN_SLOT", 
    "NOT_READY_IN_SLOTS", 
    "PLAY_LIMITS_IS_ACTIVE", 
    "RANK_RESTRICTION", 
    "ROTATION_GROUP_LOCKED", 
    "UNDEFINED", 
    "UNIT_INACTIVE_PERIPHERY_BATTLE", 
    "UNIT_INACTIVE_PERIPHERY_SORTIE", 
    "UNIT_INACTIVE_PERIPHERY_UNDEF", 
    "UNIT_IS_FULL", 
    "UNIT_IS_IN_PLAYERS_MATCHING", 
    "UNIT_IS_LOCKED", 
    "UNIT_MAINTENANCE", 
    "UNIT_MIN_CLAN_MEMBERS", 
    "UNIT_NOT_FULL", 
    "UNIT_WAITINGFORDATA", 
    "UNIT_WILL_SEARCH_PLAYERS", 
    "UNIT_WRONG_DATA", 
    "UNSUITABLE_VEHICLE", 
    "VEHICLES_GROUP_IS_FULL", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CREW_NOT_FULL", 
    "VEHICLE_INVALID_LEVEL", 
    "VEHICLE_IS_IN_BATTLE", 
    "VEHICLE_LIMITS", 
    "VEHICLE_NOT_SELECTED", 
    "VEHICLE_NOT_VALID", 
    "VEHICLE_NOT_VALID_FOR_EVENT", 
    "VEHICLE_RENT_IS_OVER", 
    "VEHICLE_WRONG_MODE", 
    "XP_PENALTY_VEHICLE_LEVELS", 
    "ZERO_TOTAL_LEVEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 351, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Python API and Object Model, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.calcCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles, Vehicle Physics and Movement

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.copyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.crewIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getC11nItemNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Crew and Skills, Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getDisclaimerTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Localization and Text, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, File System and Packages, User Interface, Resources and Configuration

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, File System and Packages, User Interface, Resources and Configuration

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Vehicles, Battle Modes and Scenarios, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Turrets and Guns, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Turrets and Guns

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, File System and Packages, User Interface, Resources and Configuration

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Turrets and Guns, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Damage and Destruction, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Hangar and Garage

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isEquipmentLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Events and Handlers, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Clans and Team Play, User Interface

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isOptionalDevicesLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isProgressionDecalsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Progression and Economy

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Matchmaker and Matchmaking, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, File System and Packages, User Interface, Resources and Configuration

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Store and Purchases, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Turrets and Guns, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

## Relationships

- fun_random.gui.feature.sub_modes.base_sub_mode.FunPeriodInfo - **INHERITS** -> gui.periodic_battles.models.PeriodInfo (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunPeriodInfo - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunPeriodInfo - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunPeriodInfo.getVO (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._PERIOD_INFO_CLASS (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getQuestsTimerLeft (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._hasPrimeStatusServer (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._createSeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getTimer (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getCurrentOrNextActiveCycleNumber (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._SeasonProvider__getNow (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getPreviousSeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.hasAnySeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._getHostList (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._getAlertBlockData (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._getAllPeripheryIDs (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.isBattlesPossible (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getSeasonsPassed (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.hasPrimeTimesLeftForCurrentCycle (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.isFrozen (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getAllSeasons (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.hasAvailablePrimeTimeServers (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._SeasonProvider__getSeasonSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getPrimeTimesForDay (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.isNotSet (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getNextSeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getEventEndTimestamp (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getCurrentCycleID (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.isAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getClosestStateChangeTime (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getSeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getCurrentCycleInfo (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getPeriodInfo (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getPrimeTimes (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getMinNonZeroPrimeDelta (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.hasPrimeTimesPassedForCurrentCycle (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.isInPrimeTime (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider._ALERT_DATA_CLASS (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.isWithinSeasonTime (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getCurrentSeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.getPrimeTimeStatus (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SeasonProvider.hasConfiguredPrimeTimeServers (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunRandomSeason - **INHERITS** -> season_common.GameSeason (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunRandomSeason - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunRandomSeason.getUserName (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.CycleStatus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.PerformanceAlertInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.PerformanceAlertInfo - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.PerformanceAlertInfo.performanceGroup (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.PerformanceAlertInfo - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.PerformanceAlertInfo._analyzeClientSystem (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.UNIT_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfig - **INHERITS** -> fun_random.helpers.server_settings._FunSubModeConfig (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfig - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfig._FunSubModeConfig__filterAllowedFields (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfig - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfig.defaults (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfig - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfig._FunSubModeConfig__packConfigPart (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfigurationProvider - **INHERITS** -> fun_random.gui.feature.configs.providers.base_configuration.FunBaseConfigurationProvider (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfigurationProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfigurationProvider.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfigurationProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunSubModeConfigurationProvider._getRuntimeConfiguration (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.PRE_QUEUE_RESTRICTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.hasAvailablePrimeTimeServers (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getPrimeTimesForDay (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getQuestsTimerLeft (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.isNotSet (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.isWithinSeasonTime (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.isInPrimeTime (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getNextSeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getTimer (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getCurrentCycleID (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getEventEndTimestamp (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getClosestStateChangeTime (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getCurrentOrNextActiveCycleNumber (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getSeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getPreviousSeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.hasAnySeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getCurrentCycleInfo (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getPeriodInfo (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.isFrozen (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.isBattlesPossible (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getSeasonsPassed (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.hasPrimeTimesLeftForCurrentCycle (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.hasPrimeTimesPassedForCurrentCycle (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getPrimeTimes (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.isAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getModeSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getAllSeasons (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getCurrentSeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.getPrimeTimeStatus (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ISeasonProvider.hasConfiguredPrimeTimeServers (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.typeDescr (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoReturn (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasTurrets (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._calcSellPrice (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.roleLabel (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.radio (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRentPromotion (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.lastCrew (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._getShortInfo (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isGroupReady (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isLocked (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getExtraIconInfo (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.roleActions (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.consumables (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentalIsActive (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.searchableShortUserName (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.settings (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.gun (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.initCrew (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRestoreAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getAnchors (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__createModules (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.clanLock (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.optDevices (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.postProgression (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.installPostProgressionItem (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isPostProgressionExists (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isWheeledTech (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.tags (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._buildCrew (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.searchableUserName (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isSelected (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isPostProgressionActive (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.mayRent (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getNewC11nItems (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasNationGroup (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.miscAttrs (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.setOutfits (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isEvent (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getOutfitComponent (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isPurchased (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoRepair (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.chassis (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoLoadFull (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.typeBigIconResource (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.bonuses (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._compare (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isTelecomRent (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.buyPrices (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isStorageHidden (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.canSell (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.tradeOffPrice (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isWotPlus (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.checkUndamagedState (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.turret (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isInBattle (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getGUIEmblemID (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.lock (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isCollectible (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.type (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.engine (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rotationGroupIdx (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isInUnit (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.iconContour (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getPerfectCrew (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.battleBoosters (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.repairCost (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.canNotBeSold (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.setupLayouts (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getMechanics (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isSeasonRent (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.discountPercentage (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isEarnCrystals (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasConsumables (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAwaitingBattle (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._parserOptDevs (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.roleActionsLabels (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isReadyToFight (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isScout (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRoleSlotExists (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.restorePrice (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getSimilarCrew (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isFreeXpReserve (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasBonusCamo (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.typeOfLockingArena (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rotationGroupNum (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isCrewLocked (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.longUserName (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isXPToTman (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.setCustomState (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoEquipFull (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAmmoEmpty (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasStyle (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.typeUserName (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasBattleTurrets (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.currentSeasonRent (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.clearCustomState (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentLeftTime (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.mayPurchase (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasOutfit (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isFavorite (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.iconSmall (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasLockMode (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isObserver (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRecentlyRestored (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasRentPackages (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.unlockedBy (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.canTradeIn (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isExternalRent (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isBroken (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.maxRentDuration (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.crew (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRented (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoEquip (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isSecret (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.ammoMinSize (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isCrewHidden (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRestorePossible (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.iconUniqueLight (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.postProgressionAvailability (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.dailyXPFactor (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentCompensation (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getUnlocksDescr (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isPremiumIGR (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.name (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isTelecomDealOver (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.level (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.canTradeOff (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasOptionalDevices (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getRentPackage (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isPreviewAllowed (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoRentStyle (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isPremium (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasLimitedRestore (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isFreeExchange (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.groupIDs (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isTelecom (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentExpiryTime (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentLeftBattles (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isUnique (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isTradeInAvailable (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasModulesToSelect (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.health (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.setCustomOutfit (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.invID (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentalIsOver (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.ammoMaxSize (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentLeftWins (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRentable (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasShells (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._getDescriptor (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.createAppliedOutfits (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isFullyElite (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.modules (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.outfits (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getCrewWithSkills (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isDisabledForBuy (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.iconUnique (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.minRentDuration (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAmmoFull (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getShopIcon (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoLoad (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.xp (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasDisclaimer (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isInPrebattle (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isCustomStateSet (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.clearPostProgression (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.shells (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isDisabled (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.mayRestore (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRentAvailable (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isCrewFull (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._mayPurchase (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getState (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAlive (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._parseCompDescr (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.compactDescr (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.battleAbilities (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isElite (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isSpecial (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isUnrecoverable (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isOutfitLocked (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.fuelTank (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.fullDescription (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentPackages (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.copyCrew (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getDisclaimerTag (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.crewIndices (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._sortByType (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.hasCrew (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isEquipmentLocked (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getCustomState (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.calcCrewBonuses (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.activeInNationGroup (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.modelState (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.role (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isModeHidden (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.minRentPrice (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRoleSlotActive (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.icon (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.userName (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getOutfit (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.installPostProgression (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.shortUserName (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.rentExpiryState (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.getBonusCamo (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Vehicle.isRotationApplied (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider.getDomains (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider.getModifiers (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider.isHiddenModifier (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider.getDomainModifiers (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ModifiersDataProvider._readClientDomain (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache.waitForSync (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache.items (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache.update (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache.fini (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache.init (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.IItemsCache.onDisconnected (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.SimpleNotifier - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getPriority (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getIconsResRoot (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getCarouselBaseCriteria (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getSubModeImpl (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.isSuitableVehicleAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.isEntryPointAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.isLastActiveCycleEnded (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.isEnabled (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.resolveVehicleViewState (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getSuitableVehicles (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.isSuitableVehicle (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getPerformanceAlertGroup (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.init (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.isSquadAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getAssetsPointer (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.hasSuitableVehicles (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.destroy (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getLocalsResRoot (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getSubModeID (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.updateSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode.getModifiersDataProvider (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.EventManager - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.EventManager.hasAnyListener (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.EventManager - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.EventManager.clear (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.EventManager - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.EventManager.register (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable.startNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable.addNotificators (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable.clearNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable.stopNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Notifiable.addNotificator (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunEventType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunEventType - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunEventType._member_type_ (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult.restriction (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult._make (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult.isValid (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult - **DECLARES_PROPERTY** -> fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult.ctx (Runtime property descriptor)
- fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult._replace (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.ValidationResult._asdict (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunTimersShifts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.NONE (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.SHELL (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.SECRET (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.BADGE (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.ALL (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.TimerNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.TimerNotifier - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.TimerNotifier._getNextNotificationDelta (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **INHERITS** -> fun_random.gui.feature.sub_modes.base_sub_mode.IFunSubMode (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **INHERITS** -> gui.game_control.season_provider.SeasonProvider (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getPriority (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode._PERIOD_INFO_CLASS (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getCarouselBaseCriteria (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getSubModeImpl (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode._updateSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode._createSeason (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getTimer (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.isLastActiveCycleEnded (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode._FunBaseSubMode__getAllowedVehiclesCriteria (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode._subModeStatusUpdate (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getPerformanceAlertGroup (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.isEnabled (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode._FunBaseSubMode__createConfigurationProvider (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.resolveVehicleViewState (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getSuitableVehicles (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.isBattlesPossible (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.init (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.hasSuitableVehicles (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getAssetsPointer (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.destroy (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getLocalsResRoot (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getModifiersDataProvider (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode._subModeStatusTick (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode._FunBaseSubMode__getSuitableVehiclesCriteria (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getIconsResRoot (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getModeSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.isEntryPointAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.isSuitableVehicleAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.updateSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.isSuitableVehicle (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.isSquadAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode._addSubModeDefaultAccountSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getEventEndTimestamp (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.isAvailable (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.FunBaseSubMode.getSubModeID (Runtime class dictionary)
- fun_random.gui.feature.sub_modes.base_sub_mode.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- fun_random.gui.feature.sub_modes.base_sub_mode.Event - **DECLARES_METHOD** -> fun_random.gui.feature.sub_modes.base_sub_mode.Event.clear (Runtime class dictionary)