# gui.ranked_battles.ranked_helpers.web_season_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.ranked_battles.ranked_helpers.web_season_provider
- **Objects:** 61
- **Updated:** 2026-12-02 11:15:57

## Objects

### gui.ranked_battles.ranked_helpers.web_season_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/ranked_battles/ranked_helpers/web_season_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BigWorld", 
    "Event", 
    "IWebController", 
    "ONE_MINUTE", 
    "RankedPositionCtx", 
    "RankedWebSeasonProvider", 
    "TOP_LEAGUE_ID", 
    "UNDEFINED_LEAGUE_ID", 
    "UNDEFINED_WEB_INFO", 
    "WebSeasonInfo", 
    "_LEAGUE_SYNC_TIME", 
    "_WEB_AVAILABLE_SYNC_TIME", 
    "_logger", 
    "adisp_process", 
    "constants", 
    "dependency", 
    "logging", 
    "namedtuple", 
    "time"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.IWebController"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.web_season_provider.ONE_MINUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Security and Validation

### gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Client-Server Communication, Equipment and Consumables

### gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_RankedWebSeasonProvider__callbackID", 
    "_RankedWebSeasonProvider__fakeInfo", 
    "_RankedWebSeasonProvider__getInvokeDelay", 
    "_RankedWebSeasonProvider__invoke", 
    "_RankedWebSeasonProvider__isStarted", 
    "_RankedWebSeasonProvider__lastUpdateTime", 
    "_RankedWebSeasonProvider__webController", 
    "_RankedWebSeasonProvider__webSeasonInfo", 
    "_setFakeSeasonInfo", 
    "clear", 
    "isStarted", 
    "lastUpdateTime", 
    "onInfoUpdated", 
    "seasonInfo", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider._RankedWebSeasonProvider__getInvokeDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider._RankedWebSeasonProvider__invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider._setFakeSeasonInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider.lastUpdateTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider.seasonInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.TOP_LEAGUE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.UNDEFINED_LEAGUE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.UNDEFINED_WEB_INFO

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "league", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "position", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "isSprinter", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "isTop", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

WebSeasonInfo(league, position, isSprinter, isTop)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSprinter", 
    "isTop", 
    "league", 
    "position"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new WebSeasonInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new WebSeasonInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo.isSprinter

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo.isTop

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo.league

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo.position

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider._LEAGUE_SYNC_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

120

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider._WEB_AVAILABLE_SYNC_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### gui.ranked_battles.ranked_helpers.web_season_provider._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.ranked_battles.ranked_helpers.web_season_provider.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### gui.ranked_battles.ranked_helpers.web_season_provider.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx.getRequestType (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx.isClanSyncRequired (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.RankedPositionCtx.isCaching (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.invalidate (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.addListener (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getAccountProfile (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.requestUsers (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getClanCommonData (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.stop (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getClanDbID (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.isLoggedOn (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.fini (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.sendRequest (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.login (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.removeListener (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getLimits (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.isAvailable (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getClanDossier (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.resyncLogin (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getWebRequester (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.isStarted (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.start (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.init (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.changeState (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getStateID (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.onStateUpdated (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.isEnabled (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.IWebController - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.ranked_battles.ranked_helpers.web_season_provider - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers.web_season_provider - **EXPOSES_RUNTIME_INSTANCE** -> gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo (Instance found in module global namespace)
- gui.ranked_battles.ranked_helpers.web_season_provider - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo.isSprinter (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo._make (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo._replace (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo.isTop (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo.position (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo.league (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.WebSeasonInfo._asdict (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider - **IMPORTS** -> time (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers.web_season_provider - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers.web_season_provider - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider._RankedWebSeasonProvider__getInvokeDelay (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider.seasonInfo (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider.lastUpdateTime (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider._RankedWebSeasonProvider__invoke (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider._setFakeSeasonInfo (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider.stop (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider - **DECLARES_PROPERTY** -> gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider.isStarted (Runtime property descriptor)
- gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider.start (Runtime class dictionary)
- gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider - **DECLARES_METHOD** -> gui.ranked_battles.ranked_helpers.web_season_provider.RankedWebSeasonProvider.clear (Runtime class dictionary)