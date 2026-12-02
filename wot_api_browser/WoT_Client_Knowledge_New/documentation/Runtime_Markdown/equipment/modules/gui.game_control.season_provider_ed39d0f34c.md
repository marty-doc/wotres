# gui.game_control.season_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_control.season_provider
- **Objects:** 169
- **Updated:** 2026-12-02 11:05:30

## Objects

### gui.game_control.season_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/season_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "AlertData", 
    "EventInfoModel", 
    "GameSeason", 
    "HOST_AVAILABILITY", 
    "IConnectionManager", 
    "ISeasonProvider", 
    "PERIOD_TO_STANDALONE", 
    "PeriodInfo", 
    "PeriodType", 
    "PrimeTime", 
    "PrimeTimeStatus", 
    "SeasonProvider", 
    "absolute_import", 
    "collapseIntervals", 
    "defaultdict", 
    "dependency", 
    "findFirst", 
    "first", 
    "g_preDefinedHosts", 
    "itemgetter", 
    "iteritems", 
    "itervalues", 
    "season_common", 
    "time_utils", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.AlertData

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

**Additional Topics:** User Interface

### gui.game_control.season_provider.AlertData._getAlertLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, periodInfo, serverShortName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.AlertData"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.AlertData._getAlertLabelParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, periodInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.AlertData"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.AlertData._getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, periodInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.AlertData"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.AlertData.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.AlertData"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.AlertData.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, periodInfo, serverShortName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.AlertData"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.AlertData.constructForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.AlertData"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.season_provider.AlertData.packCallbacks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.AlertData"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.game_control.season_provider.EventInfoModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "NO_BONUS_COUNT", 
    "_getActiveDateTimeString", 
    "_getDailyProgressResetTimeUTC", 
    "_getDateTimeString", 
    "_getStatus", 
    "_getTillTimeString", 
    "_getWeeklyProgressResetTimeUTC", 
    "getDailyProgressResetTimeDelta", 
    "getTimerMsg"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### gui.game_control.season_provider.EventInfoModel._getActiveDateTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### gui.game_control.season_provider.EventInfoModel._getDailyProgressResetTimeUTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### gui.game_control.season_provider.EventInfoModel._getDateTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timeValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### gui.game_control.season_provider.EventInfoModel._getStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### gui.game_control.season_provider.EventInfoModel._getTillTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timeValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### gui.game_control.season_provider.EventInfoModel._getWeeklyProgressResetTimeUTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### gui.game_control.season_provider.EventInfoModel.getDailyProgressResetTimeDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### gui.game_control.season_provider.EventInfoModel.getTimerMsg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.EventInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Timers and Scheduling

### gui.game_control.season_provider.GameSeason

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

**Additional Topics:** User Interface

### gui.game_control.season_provider.GameSeason._buildCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, status, start, end, number, announceOnly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.GameSeason._buildCycles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.GameSeason.getAllCycles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.GameSeason.getCycleEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.GameSeason.getCycleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.GameSeason.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.GameSeason.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.GameSeason.getCycleStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.GameSeason.getEndDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.GameSeason.getFirstCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.GameSeason.getLastActiveCycleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, now)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.GameSeason.getLastActiveCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, now)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.GameSeason.getLastCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.GameSeason.getNextByTimeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, now)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.GameSeason.getNextCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.GameSeason.getNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.GameSeason.getPassedCyclesNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.GameSeason.getPreannounceStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.GameSeason.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.GameSeason.getStartDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.GameSeason.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.GameSeason.hasActiveCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, now)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.GameSeason.hasTentativeDates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.GameSeason.isLastCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.GameSeason.isSingleCycleSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.GameSeason"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.HOST_AVAILABILITY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IGNORED", 
    "NOT_AVAILABLE", 
    "NOT_RECOMMENDED", 
    "RECOMMENDED", 
    "REQUESTED", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.IConnectionManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.season_provider.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.season_provider.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.season_provider.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols

### gui.game_control.season_provider.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.season_provider.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.season_provider.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.season_provider.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.season_provider.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.season_provider.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.season_provider.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.season_provider.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.season_provider.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.season_provider.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.season_provider.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.season_provider.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.season_provider.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols

### gui.game_control.season_provider.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Graphics and Rendering

### gui.game_control.season_provider.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols

### gui.game_control.season_provider.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.season_provider.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.season_provider.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.season_provider.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.season_provider.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.game_control.season_provider.ISeasonProvider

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

**Additional Topics:** User Interface

### gui.game_control.season_provider.ISeasonProvider.getAllSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.ISeasonProvider.getClosestStateChangeTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.ISeasonProvider.getCurrentCycleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.ISeasonProvider.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.ISeasonProvider.getCurrentOrNextActiveCycleNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.ISeasonProvider.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.ISeasonProvider.getEventEndTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.season_provider.ISeasonProvider.getLeftTimeToPrimeTimesEnd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.ISeasonProvider.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.season_provider.ISeasonProvider.getNextSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.ISeasonProvider.getPeriodInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.ISeasonProvider.getPreviousSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.ISeasonProvider.getPrimeTimeStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.ISeasonProvider.getPrimeTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.ISeasonProvider.getPrimeTimesForDay

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.ISeasonProvider.getQuestsTimerLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

**Additional Topics:** User Interface, Missions and Objectives, Timers and Scheduling

### gui.game_control.season_provider.ISeasonProvider.getSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.ISeasonProvider.getSeasonsPassed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.ISeasonProvider.getTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_control.season_provider.ISeasonProvider.hasAnySeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.ISeasonProvider.hasAvailablePrimeTimeServers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.season_provider.ISeasonProvider.hasConfiguredPrimeTimeServers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration

### gui.game_control.season_provider.ISeasonProvider.hasPrimeTimesLeftForCurrentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.ISeasonProvider.hasPrimeTimesPassedForCurrentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.ISeasonProvider.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.ISeasonProvider.isBattlesPossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

**Additional Topics:** Battle Logic, User Interface

### gui.game_control.season_provider.ISeasonProvider.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.ISeasonProvider.isInPrimeTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.ISeasonProvider.isNotSet

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.ISeasonProvider.isWithinSeasonTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.ISeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.PeriodInfo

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

**Additional Topics:** User Interface

### gui.game_control.season_provider.PeriodInfo._PeriodInfo__addBorderTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, border, techName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.PeriodInfo"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.PeriodInfo._PeriodInfo__buildDates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, timeFormatter, dateFormatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.PeriodInfo"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.PeriodInfo._PeriodInfo__buildDeltas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, deltaFormatter, bordersDeltas)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.PeriodInfo"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.PeriodInfo._PeriodInfo__buildNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.PeriodInfo"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.PeriodInfo.defaultDeltaFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (resRoot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.PeriodInfo"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.PeriodInfo.getVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.PeriodInfo"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.PeriodInfo.leftCycleBorder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cycle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.PeriodInfo"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.PeriodInfo.leftSeasonBorder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.PeriodInfo"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.PeriodInfo.rightCycleBorder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cycle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.PeriodInfo"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.PeriodInfo.rightSeasonBorder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.PeriodInfo"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.PeriodType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "AFTER_CYCLE", 
    "AFTER_SEASON", 
    "ALL_NOT_AVAILABLE", 
    "ALL_NOT_AVAILABLE_END", 
    "ALL_NOT_SET", 
    "AVAILABLE", 
    "BEFORE_CYCLE", 
    "BEFORE_SEASON", 
    "BETWEEN_CYCLES", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END", 
    "NOT_SET", 
    "STANDALONE_NOT_AVAILABLE", 
    "STANDALONE_NOT_AVAILABLE_END", 
    "STANDALONE_NOT_SET", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.PeriodType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.PeriodType"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.PrimeTime

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getAvailability", 
    "getNextPeriodStart", 
    "getPeriodsActiveForTime", 
    "getPeriodsBetween", 
    "hasAnyPeriods"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.PrimeTime.getAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, forTime, cycleEnd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.PrimeTime"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.PrimeTime.getNextPeriodStart

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.PrimeTime"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.PrimeTime.getPeriodsActiveForTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.PrimeTime"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.PrimeTime.getPeriodsBetween

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.PrimeTime"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.PrimeTime.hasAnyPeriods

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.PrimeTime"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.PrimeTimeStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider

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

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider._ALERT_DATA_CLASS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider._PERIOD_INFO_CLASS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider._SeasonProvider__getNow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider._SeasonProvider__getSeasonSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.season_provider.SeasonProvider._createSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleInfo, seasonData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider._getAlertBlockData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider._getAllPeripheryIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider._getHostList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider._hasPrimeStatusServer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.season_provider.SeasonProvider.getAllSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider.getClosestStateChangeTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider.getCurrentCycleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider.getCurrentOrNextActiveCycleNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider.getEventEndTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.season_provider.SeasonProvider.getLeftTimeToPrimeTimesEnd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider.getMinNonZeroPrimeDelta

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider.getNextSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider.getPeriodInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider.getPreviousSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider.getPrimeTimeStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider.getPrimeTimes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider.getPrimeTimesForDay

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider.getQuestsTimerLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface, Missions and Objectives, Timers and Scheduling

### gui.game_control.season_provider.SeasonProvider.getSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider.getSeasonsPassed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider.getTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_control.season_provider.SeasonProvider.hasAnySeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider.hasAvailablePrimeTimeServers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.season_provider.SeasonProvider.hasConfiguredPrimeTimeServers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration

### gui.game_control.season_provider.SeasonProvider.hasPrimeTimesLeftForCurrentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider.hasPrimeTimesPassedForCurrentCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider.isBattlesPossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** Battle Logic, User Interface

### gui.game_control.season_provider.SeasonProvider.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider.isInPrimeTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider.isNotSet

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.SeasonProvider.isWithinSeasonTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.SeasonProvider"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.collapseIntervals

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sequence)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.season_provider.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.season_provider.defaultdict"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.g_preDefinedHosts

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    {
      "name": "onCsisQueryComplete", 
      "type": "Event.Event"
    }, 
    {
      "name": "_hosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__pingRequester", 
      "type": "predefined_hosts._PingRequester"
    }, 
    {
      "name": "_isDataLoaded", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_PreDefinedHostList__csisAction", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_urlMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__autoLoginQueryState", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onCsisQueryStart", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__recommended", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__csisResponse", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__csisUrl", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_PreDefinedHostList__csisCallbackID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_nameMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__lastRoamingHosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_peripheryMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "onPingPerformed", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__availablePeripheriesByRoutingGroup", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__queryCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_PreDefinedHostList__lastCsisUpdateTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_isCSISQueryInProgress", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "predefined_hosts._PreDefinedHostList"
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.itemgetter

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

itemgetter(item, ...) --> itemgetter object

Return a callable object that fetches the given item(s) from its operand.
After f = itemgetter(2), the call f(r) returns r[2].
After g = itemgetter(2, 5, 3), the call g(r) returns (r[2], r[5], r[3])

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Python API and Object Model

### gui.game_control.season_provider.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.season_provider.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.game_control.season_provider.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.game_control.season_provider.defaultdict - **DECLARES_METHOD** -> gui.game_control.season_provider.defaultdict.copy (Runtime class dictionary)
- gui.game_control.season_provider - **IMPORTS** -> season_common (Runtime module namespace reference)
- gui.game_control.season_provider.SeasonProvider - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider._PERIOD_INFO_CLASS (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider.getQuestsTimerLeft (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider._hasPrimeStatusServer (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider._createSeason (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider.getTimer (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider.getCurrentOrNextActiveCycleNumber (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider._SeasonProvider__getNow (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider.getPreviousSeason (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider.hasAnySeason (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider._getHostList (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider._getAlertBlockData (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider._getAllPeripheryIDs (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider.isBattlesPossible (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider.getSeasonsPassed (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider.hasPrimeTimesLeftForCurrentCycle (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider.isFrozen (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider.getAllSeasons (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider.hasAvailablePrimeTimeServers (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider._SeasonProvider__getSeasonSettings (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider.getPrimeTimesForDay (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider.isNotSet (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider.getNextSeason (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider.getEventEndTimestamp (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider.getCurrentCycleID (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider.isAvailable (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider.getClosestStateChangeTime (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider.getSeason (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider.getCurrentCycleInfo (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider.getPeriodInfo (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider.getPrimeTimes (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider.getMinNonZeroPrimeDelta (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider.hasPrimeTimesPassedForCurrentCycle (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider.isInPrimeTime (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider._ALERT_DATA_CLASS (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider.isWithinSeasonTime (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider.getCurrentSeason (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider.getPrimeTimeStatus (Runtime class dictionary)
- gui.game_control.season_provider.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.SeasonProvider.hasConfiguredPrimeTimeServers (Runtime class dictionary)
- gui.game_control.season_provider.EventInfoModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.season_provider.EventInfoModel - **DECLARES_METHOD** -> gui.game_control.season_provider.EventInfoModel._getDateTimeString (Runtime class dictionary)
- gui.game_control.season_provider.EventInfoModel - **DECLARES_METHOD** -> gui.game_control.season_provider.EventInfoModel.getTimerMsg (Runtime class dictionary)
- gui.game_control.season_provider.EventInfoModel - **DECLARES_METHOD** -> gui.game_control.season_provider.EventInfoModel._getActiveDateTimeString (Runtime class dictionary)
- gui.game_control.season_provider.EventInfoModel - **DECLARES_METHOD** -> gui.game_control.season_provider.EventInfoModel._getTillTimeString (Runtime class dictionary)
- gui.game_control.season_provider.EventInfoModel - **DECLARES_METHOD** -> gui.game_control.season_provider.EventInfoModel._getWeeklyProgressResetTimeUTC (Runtime class dictionary)
- gui.game_control.season_provider.EventInfoModel - **DECLARES_METHOD** -> gui.game_control.season_provider.EventInfoModel._getDailyProgressResetTimeUTC (Runtime class dictionary)
- gui.game_control.season_provider.EventInfoModel - **DECLARES_METHOD** -> gui.game_control.season_provider.EventInfoModel._getStatus (Runtime class dictionary)
- gui.game_control.season_provider.EventInfoModel - **DECLARES_METHOD** -> gui.game_control.season_provider.EventInfoModel.getDailyProgressResetTimeDelta (Runtime class dictionary)
- gui.game_control.season_provider.PeriodType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.season_provider.PeriodType - **DECLARES_METHOD** -> gui.game_control.season_provider.PeriodType._member_type_ (Runtime class dictionary)
- gui.game_control.season_provider - **EXPOSES_RUNTIME_INSTANCE** -> predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- gui.game_control.season_provider - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.game_control.season_provider.AlertData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.season_provider.AlertData - **DECLARES_METHOD** -> gui.game_control.season_provider.AlertData.asDict (Runtime class dictionary)
- gui.game_control.season_provider.AlertData - **DECLARES_METHOD** -> gui.game_control.season_provider.AlertData._getAlertLabelParams (Runtime class dictionary)
- gui.game_control.season_provider.AlertData - **DECLARES_METHOD** -> gui.game_control.season_provider.AlertData._getTooltip (Runtime class dictionary)
- gui.game_control.season_provider.AlertData - **DECLARES_METHOD** -> gui.game_control.season_provider.AlertData._getAlertLabel (Runtime class dictionary)
- gui.game_control.season_provider.AlertData - **DECLARES_METHOD** -> gui.game_control.season_provider.AlertData.construct (Runtime class dictionary)
- gui.game_control.season_provider.AlertData - **DECLARES_METHOD** -> gui.game_control.season_provider.AlertData.constructForVehicle (Runtime class dictionary)
- gui.game_control.season_provider.AlertData - **DECLARES_METHOD** -> gui.game_control.season_provider.AlertData.packCallbacks (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.season_provider.ISeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.ISeasonProvider.hasAvailablePrimeTimeServers (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.ISeasonProvider.getPrimeTimesForDay (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.ISeasonProvider.getQuestsTimerLeft (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.ISeasonProvider.isNotSet (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.ISeasonProvider.isWithinSeasonTime (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.ISeasonProvider.isInPrimeTime (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.ISeasonProvider.getNextSeason (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.ISeasonProvider.getTimer (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.ISeasonProvider.getCurrentCycleID (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.ISeasonProvider.getEventEndTimestamp (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.ISeasonProvider.getClosestStateChangeTime (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.ISeasonProvider.getCurrentOrNextActiveCycleNumber (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.ISeasonProvider.getSeason (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.ISeasonProvider.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.ISeasonProvider.getPreviousSeason (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.ISeasonProvider.hasAnySeason (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.ISeasonProvider.getCurrentCycleInfo (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.ISeasonProvider.getPeriodInfo (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.ISeasonProvider.isFrozen (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.ISeasonProvider.isBattlesPossible (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.ISeasonProvider.getSeasonsPassed (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.ISeasonProvider.hasPrimeTimesLeftForCurrentCycle (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.ISeasonProvider.hasPrimeTimesPassedForCurrentCycle (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.ISeasonProvider.getPrimeTimes (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.ISeasonProvider.isAvailable (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.ISeasonProvider.getModeSettings (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.ISeasonProvider.getAllSeasons (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.ISeasonProvider.getCurrentSeason (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.ISeasonProvider.getPrimeTimeStatus (Runtime class dictionary)
- gui.game_control.season_provider.ISeasonProvider - **DECLARES_METHOD** -> gui.game_control.season_provider.ISeasonProvider.hasConfiguredPrimeTimeServers (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.season_provider.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.season_provider.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.season_provider.IConnectionManager.isConnected (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.season_provider.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.season_provider.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.season_provider.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.season_provider.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.season_provider.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.season_provider.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.season_provider.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.season_provider.IConnectionManager.areaID (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.season_provider.IConnectionManager.loginName (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.season_provider.IConnectionManager.disconnect (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.season_provider.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.season_provider.IConnectionManager.url (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.season_provider.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.season_provider.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.season_provider.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.season_provider.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.season_provider.IConnectionManager.databaseID (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.season_provider.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.game_control.season_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.game_control.season_provider.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.game_control.season_provider.IConnectionManager - **DECLARES_METHOD** -> gui.game_control.season_provider.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.game_control.season_provider.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.season_provider.PrimeTime - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.season_provider.PrimeTime - **DECLARES_METHOD** -> gui.game_control.season_provider.PrimeTime.getPeriodsActiveForTime (Runtime class dictionary)
- gui.game_control.season_provider.PrimeTime - **DECLARES_METHOD** -> gui.game_control.season_provider.PrimeTime.getAvailability (Runtime class dictionary)
- gui.game_control.season_provider.PrimeTime - **DECLARES_METHOD** -> gui.game_control.season_provider.PrimeTime.getNextPeriodStart (Runtime class dictionary)
- gui.game_control.season_provider.PrimeTime - **DECLARES_METHOD** -> gui.game_control.season_provider.PrimeTime.hasAnyPeriods (Runtime class dictionary)
- gui.game_control.season_provider.PrimeTime - **DECLARES_METHOD** -> gui.game_control.season_provider.PrimeTime.getPeriodsBetween (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.season_provider.GameSeason - **DECLARES_METHOD** -> gui.game_control.season_provider.GameSeason.getLastActiveCycleInfo (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason - **DECLARES_METHOD** -> gui.game_control.season_provider.GameSeason.getEndDate (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason - **DECLARES_METHOD** -> gui.game_control.season_provider.GameSeason.getCycleEndDate (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason - **DECLARES_METHOD** -> gui.game_control.season_provider.GameSeason.getCycleID (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason - **DECLARES_METHOD** -> gui.game_control.season_provider.GameSeason.getSeasonID (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason - **DECLARES_METHOD** -> gui.game_control.season_provider.GameSeason.getAllCycles (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason - **DECLARES_METHOD** -> gui.game_control.season_provider.GameSeason.getCycleStartDate (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason - **DECLARES_METHOD** -> gui.game_control.season_provider.GameSeason._buildCycles (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason - **DECLARES_METHOD** -> gui.game_control.season_provider.GameSeason.getUserName (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason - **DECLARES_METHOD** -> gui.game_control.season_provider.GameSeason.getCycleInfo (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason - **DECLARES_METHOD** -> gui.game_control.season_provider.GameSeason.getPassedCyclesNumber (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason - **DECLARES_METHOD** -> gui.game_control.season_provider.GameSeason.hasTentativeDates (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason - **DECLARES_METHOD** -> gui.game_control.season_provider.GameSeason.getPreannounceStartDate (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason - **DECLARES_METHOD** -> gui.game_control.season_provider.GameSeason.getNumber (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason - **DECLARES_METHOD** -> gui.game_control.season_provider.GameSeason.isLastCycle (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason - **DECLARES_METHOD** -> gui.game_control.season_provider.GameSeason._buildCycle (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason - **DECLARES_METHOD** -> gui.game_control.season_provider.GameSeason.getCycleOrdinalNumber (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason - **DECLARES_METHOD** -> gui.game_control.season_provider.GameSeason.getStartDate (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason - **DECLARES_METHOD** -> gui.game_control.season_provider.GameSeason.getFirstCycleInfo (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason - **DECLARES_METHOD** -> gui.game_control.season_provider.GameSeason.getNextCycleInfo (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason - **DECLARES_METHOD** -> gui.game_control.season_provider.GameSeason.isSingleCycleSeason (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason - **DECLARES_METHOD** -> gui.game_control.season_provider.GameSeason.getNextByTimeCycle (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason - **DECLARES_METHOD** -> gui.game_control.season_provider.GameSeason.hasActiveCycle (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason - **DECLARES_METHOD** -> gui.game_control.season_provider.GameSeason.getLastActiveCycleID (Runtime class dictionary)
- gui.game_control.season_provider.GameSeason - **DECLARES_METHOD** -> gui.game_control.season_provider.GameSeason.getLastCycleInfo (Runtime class dictionary)
- gui.game_control.season_provider.PeriodInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.season_provider.PeriodInfo - **DECLARES_METHOD** -> gui.game_control.season_provider.PeriodInfo.leftCycleBorder (Runtime class dictionary)
- gui.game_control.season_provider.PeriodInfo - **DECLARES_METHOD** -> gui.game_control.season_provider.PeriodInfo._PeriodInfo__buildDeltas (Runtime class dictionary)
- gui.game_control.season_provider.PeriodInfo - **DECLARES_METHOD** -> gui.game_control.season_provider.PeriodInfo.getVO (Runtime class dictionary)
- gui.game_control.season_provider.PeriodInfo - **DECLARES_METHOD** -> gui.game_control.season_provider.PeriodInfo.rightCycleBorder (Runtime class dictionary)
- gui.game_control.season_provider.PeriodInfo - **DECLARES_METHOD** -> gui.game_control.season_provider.PeriodInfo.rightSeasonBorder (Runtime class dictionary)
- gui.game_control.season_provider.PeriodInfo - **DECLARES_METHOD** -> gui.game_control.season_provider.PeriodInfo._PeriodInfo__addBorderTechName (Runtime class dictionary)
- gui.game_control.season_provider.PeriodInfo - **DECLARES_METHOD** -> gui.game_control.season_provider.PeriodInfo._PeriodInfo__buildDates (Runtime class dictionary)
- gui.game_control.season_provider.PeriodInfo - **DECLARES_METHOD** -> gui.game_control.season_provider.PeriodInfo.leftSeasonBorder (Runtime class dictionary)
- gui.game_control.season_provider.PeriodInfo - **DECLARES_METHOD** -> gui.game_control.season_provider.PeriodInfo._PeriodInfo__buildNames (Runtime class dictionary)
- gui.game_control.season_provider.PeriodInfo - **DECLARES_METHOD** -> gui.game_control.season_provider.PeriodInfo.defaultDeltaFormatter (Runtime class dictionary)
- gui.game_control.season_provider - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.season_provider.HOST_AVAILABILITY - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.season_provider - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.season_provider.itemgetter - **INHERITS** -> __builtin__.object (Runtime class __bases__)