# gui.clans.cache_providers.base_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.clans.cache_providers.base_provider
- **Objects:** 89
- **Updated:** 2026-12-02 11:04:46

## Objects

### gui.clans.cache_providers.base_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/clans/cache_providers/base_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ABCMeta", 
    "BaseProvider", 
    "CommonWebRequestCtx", 
    "Dict", 
    "DictObj", 
    "Enum", 
    "Event", 
    "IBaseProvider", 
    "IWebController", 
    "NamedTuple", 
    "Optional", 
    "RequestSettings", 
    "UpdatePeriodType", 
    "WebControllerStates", 
    "WgcgRequestResponse", 
    "_logger", 
    "abstractmethod", 
    "abstractproperty", 
    "adisp_process", 
    "defaultdict", 
    "dependency", 
    "logging", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.ABCMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_invalidation_counter", 
    "_dump_registry", 
    "register"
  ], 
  "bases": [
    "__builtin__.type"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.ABCMeta._dump_registry

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.ABCMeta"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.clans.cache_providers.base_provider.ABCMeta.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subclass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.ABCMeta"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.BaseProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_BaseProvider__isRequestingAvailable", 
    "_BaseProvider__webController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_dataNameContainer", 
    "_dataReceived", 
    "_fakeDataStorage", 
    "_getData", 
    "_getSettings", 
    "_getSettingsByDataName", 
    "_isEnabled", 
    "_requestData", 
    "_updateDataCache", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.clans.cache_providers.base_provider.IBaseProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.BaseProvider._BaseProvider__isRequestingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (settings, dataObj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.BaseProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.base_provider.BaseProvider._dataNameContainer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.base_provider.BaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.BaseProvider._dataReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataName, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.BaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.BaseProvider._fakeDataStorage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.base_provider.BaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.BaseProvider._getData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.BaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.BaseProvider._getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.BaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.clans.cache_providers.base_provider.BaseProvider._getSettingsByDataName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.BaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.clans.cache_providers.base_provider.BaseProvider._isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.base_provider.BaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.BaseProvider._requestData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.BaseProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.base_provider.BaseProvider._updateDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataName, updater)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.BaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.BaseProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.BaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.BaseProvider.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.BaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.CommonWebRequestCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_getOwnClanDbID", 
    "getCooldown", 
    "getDataObj", 
    "getDefDataObj", 
    "getFields", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestCtx"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.base_provider.CommonWebRequestCtx._getOwnClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.base_provider.CommonWebRequestCtx.getCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.base_provider.CommonWebRequestCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.base_provider.CommonWebRequestCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.base_provider.CommonWebRequestCtx.getFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.base_provider.CommonWebRequestCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.base_provider.CommonWebRequestCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.base_provider.CommonWebRequestCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.CommonWebRequestCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.base_provider.Dict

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.Dict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.DictObj

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.Enum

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.Enum"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.IBaseProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.IBaseProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.IBaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.IBaseProvider.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.IBaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.IWebController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.base_provider.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### gui.clans.cache_providers.base_provider.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.base_provider.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.IWebController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.NamedTuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typename, fields)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.RequestSettings

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

RequestSettings(context, isCached, updatePeriodType, updateKwargs)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "context", 
    "isCached", 
    "updateKwargs", 
    "updatePeriodType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.clans.cache_providers.base_provider.RequestSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.RequestSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.base_provider.RequestSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new RequestSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.RequestSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.base_provider.RequestSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new RequestSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.RequestSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.base_provider.RequestSettings.context

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.base_provider.RequestSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.clans.cache_providers.base_provider.RequestSettings.isCached

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.base_provider.RequestSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.base_provider.RequestSettings.updateKwargs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.base_provider.RequestSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.base_provider.RequestSettings.updatePeriodType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.base_provider.RequestSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.base_provider.UpdatePeriodType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "AFTER_BATTLE", 
    "BY_TIME", 
    "NONE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.UpdatePeriodType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.UpdatePeriodType"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.WebControllerStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_AVAILABLE", 
    "STATE_DISABLED", 
    "STATE_NOT_DEFINED", 
    "STATE_ROAMING", 
    "STATE_UNAVAILABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.WgcgRequestResponse

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clone", 
    "getCode", 
    "getDataByKey", 
    "getHeaderByKey", 
    "isSuccess", 
    "mergeData"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.Response"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.base_provider.WgcgRequestResponse.clone

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.WgcgRequestResponse"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.base_provider.WgcgRequestResponse.getCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.WgcgRequestResponse"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.base_provider.WgcgRequestResponse.getDataByKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.WgcgRequestResponse"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.base_provider.WgcgRequestResponse.getHeaderByKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.WgcgRequestResponse"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.base_provider.WgcgRequestResponse.isSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.WgcgRequestResponse"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.base_provider.WgcgRequestResponse.mergeData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.WgcgRequestResponse"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.base_provider._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.clans.cache_providers.base_provider.abstractmethod

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (funcobj)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.abstractproperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.clans.cache_providers.base_provider.defaultdict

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.clans.cache_providers.base_provider.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.base_provider.defaultdict"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.clans.cache_providers.base_provider.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.clans.cache_providers.base_provider.defaultdict - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.defaultdict.copy (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.RequestSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.cache_providers.base_provider.RequestSettings - **DECLARES_PROPERTY** -> gui.clans.cache_providers.base_provider.RequestSettings.updatePeriodType (Runtime property descriptor)
- gui.clans.cache_providers.base_provider.RequestSettings - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.RequestSettings._make (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.RequestSettings - **DECLARES_PROPERTY** -> gui.clans.cache_providers.base_provider.RequestSettings.isCached (Runtime property descriptor)
- gui.clans.cache_providers.base_provider.RequestSettings - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.RequestSettings._replace (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.RequestSettings - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.RequestSettings._asdict (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.RequestSettings - **DECLARES_PROPERTY** -> gui.clans.cache_providers.base_provider.RequestSettings.updateKwargs (Runtime property descriptor)
- gui.clans.cache_providers.base_provider.RequestSettings - **DECLARES_PROPERTY** -> gui.clans.cache_providers.base_provider.RequestSettings.context (Runtime property descriptor)
- gui.clans.cache_providers.base_provider - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.clans.cache_providers.base_provider.IBaseProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.cache_providers.base_provider.IBaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.IBaseProvider.start (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IBaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.IBaseProvider.stop (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.cache_providers.base_provider.IWebController - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.IWebController.invalidate (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.IWebController.addListener (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.IWebController.getAccountProfile (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.IWebController.requestUsers (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.IWebController.getClanCommonData (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.IWebController.stop (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.IWebController.getClanDbID (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.IWebController.isLoggedOn (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.IWebController.fini (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.IWebController.sendRequest (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.IWebController.login (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.IWebController.removeListener (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.IWebController.getLimits (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.IWebController.isAvailable (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.IWebController.getClanDossier (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.IWebController.resyncLogin (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.IWebController.getWebRequester (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController - **DECLARES_PROPERTY** -> gui.clans.cache_providers.base_provider.IWebController.isStarted (Runtime property descriptor)
- gui.clans.cache_providers.base_provider.IWebController - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.IWebController.start (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.IWebController.init (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.IWebController.changeState (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.IWebController.getStateID (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.IWebController.onStateUpdated (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.IWebController.isEnabled (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.IWebController - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.clans.cache_providers.base_provider - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.clans.cache_providers.base_provider.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.clans.cache_providers.base_provider.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- gui.clans.cache_providers.base_provider.Dict - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.Dict._gorg (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.BaseProvider - **INHERITS** -> gui.clans.cache_providers.base_provider.IBaseProvider (Runtime class __bases__)
- gui.clans.cache_providers.base_provider.BaseProvider - **DECLARES_PROPERTY** -> gui.clans.cache_providers.base_provider.BaseProvider._isEnabled (Runtime property descriptor)
- gui.clans.cache_providers.base_provider.BaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.BaseProvider._getSettings (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.BaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.BaseProvider.stop (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.BaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.BaseProvider._dataReceived (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.BaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.BaseProvider._updateDataCache (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.BaseProvider - **DECLARES_PROPERTY** -> gui.clans.cache_providers.base_provider.BaseProvider._dataNameContainer (Runtime property descriptor)
- gui.clans.cache_providers.base_provider.BaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.BaseProvider._BaseProvider__isRequestingAvailable (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.BaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.BaseProvider._getData (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.BaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.BaseProvider._getSettingsByDataName (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.BaseProvider - **DECLARES_PROPERTY** -> gui.clans.cache_providers.base_provider.BaseProvider._fakeDataStorage (Runtime property descriptor)
- gui.clans.cache_providers.base_provider.BaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.BaseProvider.start (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.BaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.BaseProvider._requestData (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.UpdatePeriodType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.clans.cache_providers.base_provider.UpdatePeriodType - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.UpdatePeriodType._member_type_ (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.ABCMeta - **INHERITS** -> __builtin__.type (Runtime class __bases__)
- gui.clans.cache_providers.base_provider.ABCMeta - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.ABCMeta._dump_registry (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.ABCMeta - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.ABCMeta.register (Runtime class dictionary)
- gui.clans.cache_providers.base_provider - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.clans.cache_providers.base_provider.abstractproperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.clans.cache_providers.base_provider.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.cache_providers.base_provider.Enum - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.Enum._member_type_ (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.Enum - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.Enum._convert (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.DictObj - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.clans.cache_providers.base_provider - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.clans.cache_providers.base_provider.WgcgRequestResponse - **INHERITS** -> gui.shared.utils.requesters.abstract.Response (Runtime class __bases__)
- gui.clans.cache_providers.base_provider.WgcgRequestResponse - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.WgcgRequestResponse.isSuccess (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.WgcgRequestResponse - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.WgcgRequestResponse.getHeaderByKey (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.WgcgRequestResponse - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.WgcgRequestResponse.getDataByKey (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.WgcgRequestResponse - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.WgcgRequestResponse.mergeData (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.WgcgRequestResponse - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.WgcgRequestResponse.getCode (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.WgcgRequestResponse - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.WgcgRequestResponse.clone (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.CommonWebRequestCtx - **INHERITS** -> gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.clans.cache_providers.base_provider.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.CommonWebRequestCtx.isClanSyncRequired (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.CommonWebRequestCtx.isCaching (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.CommonWebRequestCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.CommonWebRequestCtx.getDataObj (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.CommonWebRequestCtx._getOwnClanDbID (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.CommonWebRequestCtx.getFields (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.CommonWebRequestCtx.getCooldown (Runtime class dictionary)
- gui.clans.cache_providers.base_provider.CommonWebRequestCtx - **DECLARES_METHOD** -> gui.clans.cache_providers.base_provider.CommonWebRequestCtx.getDefDataObj (Runtime class dictionary)
- gui.clans.cache_providers.base_provider - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.clans.cache_providers.base_provider.WebControllerStates - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.cache_providers.base_provider - **IMPORTS** -> Event (Runtime module namespace reference)