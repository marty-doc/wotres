# gui.clans.cache_providers.stronghold_event_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.clans.cache_providers.stronghold_event_provider
- **Objects:** 48
- **Updated:** 2026-12-02 11:04:47

## Objects

### gui.clans.cache_providers.stronghold_event_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/clans/cache_providers/stronghold_event_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BaseProvider", 
    "CLAN_ROLES", 
    "CONST_CONTAINER", 
    "RequestSettings", 
    "StrongholdEventProvider", 
    "StrongholdEventSettingsCtx", 
    "UpdatePeriodType", 
    "_DataNames", 
    "getStrongholdEventEnabled", 
    "time_utils", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.BaseProvider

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.BaseProvider._BaseProvider__isRequestingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (settings, dataObj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.BaseProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.BaseProvider._dataNameContainer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.BaseProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.BaseProvider._dataReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataName, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.BaseProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.BaseProvider._fakeDataStorage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.BaseProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.BaseProvider._getData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.BaseProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.BaseProvider._getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.BaseProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.cache_providers.stronghold_event_provider.BaseProvider._getSettingsByDataName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.BaseProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.cache_providers.stronghold_event_provider.BaseProvider._isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.BaseProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.BaseProvider._requestData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.BaseProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.BaseProvider._updateDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataName, updater)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.BaseProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.BaseProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.BaseProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.BaseProvider.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.BaseProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.CLAN_ROLES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "COMMANDER", 
    "DIPLOMAT", 
    "FLAGS_TO_ROLES", 
    "JUNIOR", 
    "LEADER", 
    "PRIVATE", 
    "RECRUIT", 
    "RECRUITER", 
    "RESERVIST", 
    "STAFF", 
    "TREASURER", 
    "VICE_LEADER", 
    "getFlagByRole", 
    "getRole"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.CLAN_ROLES.getFlagByRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, memberRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.CLAN_ROLES"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.CLAN_ROLES.getRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, memberFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.CLAN_ROLES"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.RequestSettings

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.RequestSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.RequestSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.RequestSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new RequestSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.RequestSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.RequestSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new RequestSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.RequestSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.RequestSettings.context

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.RequestSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.RequestSettings.isCached

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.RequestSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.RequestSettings.updateKwargs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.RequestSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.RequestSettings.updatePeriodType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.RequestSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_dataNameContainer", 
    "_getSettings", 
    "_isEnabled", 
    "canUnfreezeVehicles", 
    "getSettings", 
    "isRunning", 
    "start"
  ], 
  "bases": [
    "gui.clans.cache_providers.base_provider.BaseProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider._dataNameContainer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider._getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider._isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider.canUnfreezeVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider.isRunning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.StrongholdEventSettingsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getDataObj", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.cache_providers.stronghold_event_provider.StrongholdEventSettingsCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.StrongholdEventSettingsCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.cache_providers.stronghold_event_provider.StrongholdEventSettingsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.StrongholdEventSettingsCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.StrongholdEventSettingsCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.StrongholdEventSettingsCtx"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.clans.cache_providers.stronghold_event_provider.UpdatePeriodType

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.UpdatePeriodType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.stronghold_event_provider.UpdatePeriodType"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider._DataNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "SETTINGS", 
    "_CONST_CONTAINER__keyByValue"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.clans.cache_providers.stronghold_event_provider.getStrongholdEventEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.clans.cache_providers.stronghold_event_provider.UpdatePeriodType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_event_provider.UpdatePeriodType - **DECLARES_METHOD** -> gui.clans.cache_providers.stronghold_event_provider.UpdatePeriodType._member_type_ (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER - **DECLARES_METHOD** -> gui.clans.cache_providers.stronghold_event_provider.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider._DataNames - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_event_provider.RequestSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_event_provider.RequestSettings - **DECLARES_PROPERTY** -> gui.clans.cache_providers.stronghold_event_provider.RequestSettings.updatePeriodType (Runtime property descriptor)
- gui.clans.cache_providers.stronghold_event_provider.RequestSettings - **DECLARES_METHOD** -> gui.clans.cache_providers.stronghold_event_provider.RequestSettings._make (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.RequestSettings - **DECLARES_PROPERTY** -> gui.clans.cache_providers.stronghold_event_provider.RequestSettings.isCached (Runtime property descriptor)
- gui.clans.cache_providers.stronghold_event_provider.RequestSettings - **DECLARES_METHOD** -> gui.clans.cache_providers.stronghold_event_provider.RequestSettings._replace (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.RequestSettings - **DECLARES_METHOD** -> gui.clans.cache_providers.stronghold_event_provider.RequestSettings._asdict (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.RequestSettings - **DECLARES_PROPERTY** -> gui.clans.cache_providers.stronghold_event_provider.RequestSettings.updateKwargs (Runtime property descriptor)
- gui.clans.cache_providers.stronghold_event_provider.RequestSettings - **DECLARES_PROPERTY** -> gui.clans.cache_providers.stronghold_event_provider.RequestSettings.context (Runtime property descriptor)
- gui.clans.cache_providers.stronghold_event_provider - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.clans.cache_providers.stronghold_event_provider.StrongholdEventSettingsCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_event_provider.StrongholdEventSettingsCtx - **DECLARES_METHOD** -> gui.clans.cache_providers.stronghold_event_provider.StrongholdEventSettingsCtx.getRequestType (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.StrongholdEventSettingsCtx - **DECLARES_METHOD** -> gui.clans.cache_providers.stronghold_event_provider.StrongholdEventSettingsCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.StrongholdEventSettingsCtx - **DECLARES_METHOD** -> gui.clans.cache_providers.stronghold_event_provider.StrongholdEventSettingsCtx.getDataObj (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.clans.cache_providers.stronghold_event_provider.BaseProvider - **INHERITS** -> gui.clans.cache_providers.base_provider.IBaseProvider (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_event_provider.BaseProvider - **DECLARES_PROPERTY** -> gui.clans.cache_providers.stronghold_event_provider.BaseProvider._isEnabled (Runtime property descriptor)
- gui.clans.cache_providers.stronghold_event_provider.BaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.stronghold_event_provider.BaseProvider._getSettings (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.BaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.stronghold_event_provider.BaseProvider.stop (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.BaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.stronghold_event_provider.BaseProvider._dataReceived (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.BaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.stronghold_event_provider.BaseProvider._updateDataCache (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.BaseProvider - **DECLARES_PROPERTY** -> gui.clans.cache_providers.stronghold_event_provider.BaseProvider._dataNameContainer (Runtime property descriptor)
- gui.clans.cache_providers.stronghold_event_provider.BaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.stronghold_event_provider.BaseProvider._BaseProvider__isRequestingAvailable (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.BaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.stronghold_event_provider.BaseProvider._getData (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.BaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.stronghold_event_provider.BaseProvider._getSettingsByDataName (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.BaseProvider - **DECLARES_PROPERTY** -> gui.clans.cache_providers.stronghold_event_provider.BaseProvider._fakeDataStorage (Runtime property descriptor)
- gui.clans.cache_providers.stronghold_event_provider.BaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.stronghold_event_provider.BaseProvider.start (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.BaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.stronghold_event_provider.BaseProvider._requestData (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider - **INHERITS** -> gui.clans.cache_providers.base_provider.BaseProvider (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider.isRunning (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider - **DECLARES_PROPERTY** -> gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider._isEnabled (Runtime property descriptor)
- gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider._getSettings (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider.canUnfreezeVehicles (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider.getSettings (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider.start (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider - **DECLARES_PROPERTY** -> gui.clans.cache_providers.stronghold_event_provider.StrongholdEventProvider._dataNameContainer (Runtime property descriptor)
- gui.clans.cache_providers.stronghold_event_provider - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.clans.cache_providers.stronghold_event_provider.CLAN_ROLES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.cache_providers.stronghold_event_provider.CLAN_ROLES - **DECLARES_METHOD** -> gui.clans.cache_providers.stronghold_event_provider.CLAN_ROLES.getFlagByRole (Runtime class dictionary)
- gui.clans.cache_providers.stronghold_event_provider.CLAN_ROLES - **DECLARES_METHOD** -> gui.clans.cache_providers.stronghold_event_provider.CLAN_ROLES.getRole (Runtime class dictionary)