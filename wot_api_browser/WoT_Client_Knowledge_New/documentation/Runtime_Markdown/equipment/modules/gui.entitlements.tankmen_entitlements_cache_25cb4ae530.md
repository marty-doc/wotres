# gui.entitlements.tankmen_entitlements_cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.entitlements.tankmen_entitlements_cache
- **Objects:** 68
- **Updated:** 2026-12-02 11:05:00

## Objects

### gui.entitlements.tankmen_entitlements_cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/entitlements/tankmen_entitlements_cache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AgateGetInventoryEntitlementsCtx", 
    "BigWorld", 
    "Entitlement", 
    "Enum", 
    "IWebController", 
    "TankmenEntitlementsCache", 
    "_DELAY", 
    "_FilterKeys", 
    "_FilterOperators", 
    "_logger", 
    "adisp_process", 
    "dependency", 
    "logging", 
    "namedtuple", 
    "partial", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_AgateGetInventoryEntitlementsCtx__entitlementsFilter", 
    "_AgateGetInventoryEntitlementsCtx__makeRequestArgsForValues", 
    "_FilterKeys", 
    "_FilterOperators", 
    "createFilterByCodes", 
    "createFilterByTags", 
    "getEntitlementsFilter", 
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx._AgateGetInventoryEntitlementsCtx__makeRequestArgsForValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, valuesList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx._FilterKeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx"
}

**Additional Topics:** User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx._FilterOperators

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx"
}

**Additional Topics:** User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx.createFilterByCodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, codes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx"
}

**Additional Topics:** User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx.createFilterByTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx"
}

**Additional Topics:** User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx.getEntitlementsFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx"
}

**Additional Topics:** User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx"
}

**Additional Topics:** User Interface, Security and Validation, Vehicles

### gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx"
}

**Additional Topics:** User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.Entitlement

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Entitlement(code, tags, amount)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "amount", 
    "code", 
    "tags"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.Entitlement._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.Entitlement"
}

**Additional Topics:** User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.Entitlement._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Entitlement object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.Entitlement"
}

**Additional Topics:** User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.Entitlement._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Entitlement object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.Entitlement"
}

**Additional Topics:** User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.Entitlement.amount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.Entitlement"
}

**Additional Topics:** User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.Entitlement.code

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.Entitlement"
}

**Additional Topics:** User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.Entitlement.tags

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.Entitlement"
}

**Additional Topics:** User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.Enum"
}

**Additional Topics:** User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.Enum"
}

**Additional Topics:** User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.IWebController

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

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.entitlements.tankmen_entitlements_cache.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Security and Validation, Vehicles

### gui.entitlements.tankmen_entitlements_cache.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.entitlements.tankmen_entitlements_cache.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### gui.entitlements.tankmen_entitlements_cache.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_TankmenEntitlementsCache__balanceCache", 
    "_TankmenEntitlementsCache__createEntitlementFromResponse", 
    "_TankmenEntitlementsCache__createFilter", 
    "_TankmenEntitlementsCache__createFilterByTags", 
    "_TankmenEntitlementsCache__isSyncing", 
    "_TankmenEntitlementsCache__request", 
    "_TankmenEntitlementsCache__web", 
    "clear", 
    "getBalance", 
    "update", 
    "updateWithDelay"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache._TankmenEntitlementsCache__createEntitlementFromResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, response)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache._TankmenEntitlementsCache__createFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache._TankmenEntitlementsCache__createFilterByTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache._TankmenEntitlementsCache__request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache.getBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entitlementsFilter, onResponseCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache.updateWithDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filter, onResponseCallback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache"
}

**Additional Topics:** User Interface, Timers and Scheduling, Vehicles

### gui.entitlements.tankmen_entitlements_cache._DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Timers and Scheduling, Vehicles

### gui.entitlements.tankmen_entitlements_cache._FilterKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CODE", 
    "TAG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache._FilterKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache._FilterKeys"
}

**Additional Topics:** User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache._FilterOperators

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "EQ", 
    "IN", 
    "NEQ", 
    "NOT_IN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache._FilterOperators._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.entitlements.tankmen_entitlements_cache._FilterOperators"
}

**Additional Topics:** User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Vehicles

### gui.entitlements.tankmen_entitlements_cache.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Vehicles

### gui.entitlements.tankmen_entitlements_cache.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.entitlements.tankmen_entitlements_cache.partial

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

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache.updateWithDelay (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache.getBalance (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache.clear (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache.update (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache._TankmenEntitlementsCache__request (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache._TankmenEntitlementsCache__createEntitlementFromResponse (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache._TankmenEntitlementsCache__createFilterByTags (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.TankmenEntitlementsCache._TankmenEntitlementsCache__createFilter (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.entitlements.tankmen_entitlements_cache.IWebController - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.IWebController.invalidate (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.IWebController.addListener (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.IWebController.getAccountProfile (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.IWebController.requestUsers (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.IWebController.getClanCommonData (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.IWebController.stop (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.IWebController.getClanDbID (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.IWebController.isLoggedOn (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.IWebController.fini (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.IWebController.sendRequest (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.IWebController.login (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.IWebController.removeListener (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.IWebController.getLimits (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.IWebController.isAvailable (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.IWebController.getClanDossier (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.IWebController.resyncLogin (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.IWebController.getWebRequester (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController - **DECLARES_PROPERTY** -> gui.entitlements.tankmen_entitlements_cache.IWebController.isStarted (Runtime property descriptor)
- gui.entitlements.tankmen_entitlements_cache.IWebController - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.IWebController.start (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.IWebController.init (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.IWebController.changeState (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.IWebController.getStateID (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.IWebController.onStateUpdated (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.IWebController.isEnabled (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.IWebController - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.entitlements.tankmen_entitlements_cache.Entitlement - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.entitlements.tankmen_entitlements_cache.Entitlement - **DECLARES_PROPERTY** -> gui.entitlements.tankmen_entitlements_cache.Entitlement.code (Runtime property descriptor)
- gui.entitlements.tankmen_entitlements_cache.Entitlement - **DECLARES_PROPERTY** -> gui.entitlements.tankmen_entitlements_cache.Entitlement.tags (Runtime property descriptor)
- gui.entitlements.tankmen_entitlements_cache.Entitlement - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.Entitlement._make (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.Entitlement - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.Entitlement._replace (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.Entitlement - **DECLARES_PROPERTY** -> gui.entitlements.tankmen_entitlements_cache.Entitlement.amount (Runtime property descriptor)
- gui.entitlements.tankmen_entitlements_cache.Entitlement - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.Entitlement._asdict (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.entitlements.tankmen_entitlements_cache.Enum - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.Enum._member_type_ (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.Enum - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.Enum._convert (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache._FilterKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.entitlements.tankmen_entitlements_cache._FilterKeys - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache._FilterKeys._member_type_ (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx.isClanSyncRequired (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx.createFilterByCodes (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx._FilterKeys (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx.getRequestType (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx.isCaching (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx._AgateGetInventoryEntitlementsCtx__makeRequestArgsForValues (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx.createFilterByTags (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx.getEntitlementsFilter (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache.AgateGetInventoryEntitlementsCtx._FilterOperators (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.entitlements.tankmen_entitlements_cache - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.entitlements.tankmen_entitlements_cache - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.entitlements.tankmen_entitlements_cache.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.entitlements.tankmen_entitlements_cache._FilterOperators - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.entitlements.tankmen_entitlements_cache._FilterOperators - **DECLARES_METHOD** -> gui.entitlements.tankmen_entitlements_cache._FilterOperators._member_type_ (Runtime class dictionary)
- gui.entitlements.tankmen_entitlements_cache - **IMPORTS** -> BigWorld (Runtime module namespace reference)