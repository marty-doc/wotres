# gui.game_control.wotlda.requester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.game_control.wotlda.requester
- **Objects:** 74
- **Updated:** 2026-12-02 11:05:39

## Objects

### gui.game_control.wotlda.requester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/wotlda/requester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "AsyncReturn", 
    "BrokenPromiseError", 
    "Callable", 
    "Dict", 
    "EasyTankEquipCtx", 
    "GenericLoadoutAssistanceCtx", 
    "IWebController", 
    "LoadoutsAssistantCtx", 
    "Optional", 
    "QUARTER", 
    "Set", 
    "SupportedWotldaLoadoutType", 
    "TimeoutError", 
    "Tuple", 
    "WotldaRequester", 
    "WotldaResponse", 
    "_logger", 
    "absolute_import", 
    "adisp", 
    "await_callback", 
    "delay", 
    "dependency", 
    "logging", 
    "partial", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.BrokenPromiseError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.Callable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Python API and Object Model

### gui.game_control.wotlda.requester.Callable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.Callable"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Python API and Object Model

### gui.game_control.wotlda.requester.Dict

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

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.Dict"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.EasyTankEquipCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_LOADOUT_TYPES"
  ], 
  "bases": [
    "gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.game_control.wotlda.requester.GenericLoadoutAssistanceCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "addLoadoutTypes"
  ], 
  "bases": [
    "gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.GenericLoadoutAssistanceCtx.addLoadoutTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, types)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.GenericLoadoutAssistanceCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.IWebController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.wotlda.requester.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wotlda.requester.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wotlda.requester.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wotlda.requester.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wotlda.requester.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.wotlda.requester.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, User Interface

### gui.game_control.wotlda.requester.LoadoutsAssistantCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_LOADOUT_TYPES", 
    "getClientCacheUpdatedAt", 
    "getLoadoutTypes", 
    "getLoadoutTypesForRequest", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.LoadoutsAssistantCtx.getClientCacheUpdatedAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.LoadoutsAssistantCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.LoadoutsAssistantCtx.getLoadoutTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.LoadoutsAssistantCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.LoadoutsAssistantCtx.getLoadoutTypesForRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.LoadoutsAssistantCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.LoadoutsAssistantCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.LoadoutsAssistantCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.LoadoutsAssistantCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.LoadoutsAssistantCtx"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Security and Validation

### gui.game_control.wotlda.requester.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.QUARTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

15

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.Set

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.Set._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.Set"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.SupportedWotldaLoadoutType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CREW", 
    "EASY_TANK_EQUIP", 
    "ONSLAUGHT", 
    "RANDOM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.SupportedWotldaLoadoutType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.SupportedWotldaLoadoutType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.TimeoutError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Timers and Scheduling

### gui.game_control.wotlda.requester.Tuple

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.Tuple"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.WotldaRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "MAX_REQUEST_RETRIES", 
    "_getLoadouts", 
    "_requestLoadouts", 
    "_webController", 
    "destroy", 
    "getEasyTankEquipLoadouts", 
    "getSubscriptionLoadouts"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.WotldaRequester._getLoadouts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.WotldaRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.WotldaRequester._requestLoadouts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.WotldaRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.WotldaRequester.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.WotldaRequester"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.WotldaRequester.getEasyTankEquipLoadouts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.WotldaRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.game_control.wotlda.requester.WotldaRequester.getSubscriptionLoadouts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.WotldaRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.WotldaResponse

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "getData", 
    "getLoadoutsByType", 
    "getTimestamp", 
    "hasRequestFailed", 
    "isNotModified", 
    "isServiceUnavailable", 
    "isSuccess", 
    "setException"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.WotldaResponse.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.WotldaResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.WotldaResponse.getLoadoutsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadoutType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.WotldaResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.WotldaResponse.getTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.WotldaResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.WotldaResponse.hasRequestFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.WotldaResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.WotldaResponse.isNotModified

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.WotldaResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.WotldaResponse.isServiceUnavailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.WotldaResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.WotldaResponse.isSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.WotldaResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.WotldaResponse.setException

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, exception)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wotlda.requester.WotldaResponse"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Missions and Objectives

### gui.game_control.wotlda.requester._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Missions and Objectives

### gui.game_control.wotlda.requester.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.delay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timeout)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Timers and Scheduling

### gui.game_control.wotlda.requester.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.wotlda.requester.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- gui.game_control.wotlda.requester.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wotlda.requester.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.game_control.wotlda.requester.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wotlda.requester.IWebController - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.IWebController.invalidate (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.IWebController.addListener (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.IWebController.getAccountProfile (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.IWebController.requestUsers (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.IWebController.getClanCommonData (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.IWebController.stop (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.IWebController.getClanDbID (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.IWebController.isLoggedOn (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.IWebController.fini (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.IWebController.sendRequest (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.IWebController.login (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.IWebController.removeListener (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.IWebController.getLimits (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.IWebController.isAvailable (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.IWebController.getClanDossier (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.IWebController.resyncLogin (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.IWebController.getWebRequester (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController - **DECLARES_PROPERTY** -> gui.game_control.wotlda.requester.IWebController.isStarted (Runtime property descriptor)
- gui.game_control.wotlda.requester.IWebController - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.IWebController.start (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.IWebController.init (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.IWebController.changeState (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.IWebController.getStateID (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.IWebController.onStateUpdated (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.IWebController.isEnabled (Runtime class dictionary)
- gui.game_control.wotlda.requester.IWebController - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.game_control.wotlda.requester - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.wotlda.requester.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.game_control.wotlda.requester.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- gui.game_control.wotlda.requester.Dict - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.Dict._gorg (Runtime class dictionary)
- gui.game_control.wotlda.requester.TimeoutError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- gui.game_control.wotlda.requester.GenericLoadoutAssistanceCtx - **INHERITS** -> gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx (Runtime class __bases__)
- gui.game_control.wotlda.requester.GenericLoadoutAssistanceCtx - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.GenericLoadoutAssistanceCtx.addLoadoutTypes (Runtime class dictionary)
- gui.game_control.wotlda.requester.EasyTankEquipCtx - **INHERITS** -> gui.wgcg.loadouts_assistant.context.LoadoutsAssistantCtx (Runtime class __bases__)
- gui.game_control.wotlda.requester - **IMPORTS** -> adisp (Runtime module namespace reference)
- gui.game_control.wotlda.requester.Set - **INHERITS** -> __builtin__.set (Runtime class __bases__)
- gui.game_control.wotlda.requester.Set - **INHERITS** -> typing.MutableSet (Runtime class __bases__)
- gui.game_control.wotlda.requester.Set - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.Set._gorg (Runtime class dictionary)
- gui.game_control.wotlda.requester - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.wotlda.requester.WotldaResponse - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wotlda.requester.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.WotldaResponse.isServiceUnavailable (Runtime class dictionary)
- gui.game_control.wotlda.requester.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.WotldaResponse.getLoadoutsByType (Runtime class dictionary)
- gui.game_control.wotlda.requester.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.WotldaResponse.setException (Runtime class dictionary)
- gui.game_control.wotlda.requester.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.WotldaResponse.hasRequestFailed (Runtime class dictionary)
- gui.game_control.wotlda.requester.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.WotldaResponse.isSuccess (Runtime class dictionary)
- gui.game_control.wotlda.requester.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.WotldaResponse.getTimestamp (Runtime class dictionary)
- gui.game_control.wotlda.requester.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.WotldaResponse.getData (Runtime class dictionary)
- gui.game_control.wotlda.requester.WotldaResponse - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.WotldaResponse.isNotModified (Runtime class dictionary)
- gui.game_control.wotlda.requester.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.wotlda.requester.Tuple - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.Tuple._gorg (Runtime class dictionary)
- gui.game_control.wotlda.requester.LoadoutsAssistantCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.game_control.wotlda.requester.LoadoutsAssistantCtx - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.LoadoutsAssistantCtx.getLoadoutTypes (Runtime class dictionary)
- gui.game_control.wotlda.requester.LoadoutsAssistantCtx - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.LoadoutsAssistantCtx.getLoadoutTypesForRequest (Runtime class dictionary)
- gui.game_control.wotlda.requester.LoadoutsAssistantCtx - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.LoadoutsAssistantCtx.getClientCacheUpdatedAt (Runtime class dictionary)
- gui.game_control.wotlda.requester.LoadoutsAssistantCtx - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.LoadoutsAssistantCtx.getRequestType (Runtime class dictionary)
- gui.game_control.wotlda.requester.LoadoutsAssistantCtx - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.LoadoutsAssistantCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.game_control.wotlda.requester.BrokenPromiseError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- gui.game_control.wotlda.requester.Callable - **INHERITS** -> _abcoll.Callable (Runtime class __bases__)
- gui.game_control.wotlda.requester.Callable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wotlda.requester.Callable - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.Callable._gorg (Runtime class dictionary)
- gui.game_control.wotlda.requester - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.wotlda.requester.SupportedWotldaLoadoutType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.wotlda.requester.SupportedWotldaLoadoutType - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.SupportedWotldaLoadoutType._member_type_ (Runtime class dictionary)
- gui.game_control.wotlda.requester.WotldaRequester - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wotlda.requester.WotldaRequester - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.WotldaRequester.getEasyTankEquipLoadouts (Runtime class dictionary)
- gui.game_control.wotlda.requester.WotldaRequester - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.WotldaRequester._getLoadouts (Runtime class dictionary)
- gui.game_control.wotlda.requester.WotldaRequester - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.WotldaRequester._requestLoadouts (Runtime class dictionary)
- gui.game_control.wotlda.requester.WotldaRequester - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.WotldaRequester.getSubscriptionLoadouts (Runtime class dictionary)
- gui.game_control.wotlda.requester.WotldaRequester - **DECLARES_METHOD** -> gui.game_control.wotlda.requester.WotldaRequester.destroy (Runtime class dictionary)