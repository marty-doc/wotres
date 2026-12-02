# gui.clans.cache_providers.clan_supply_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/gui.clans.cache_providers.clan_supply_provider
- **Objects:** 55
- **Updated:** 2026-12-02 11:04:46

## Objects

### gui.clans.cache_providers.clan_supply_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/clans/cache_providers/clan_supply_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BaseProvider", 
    "ClanSupplyProvider", 
    "DataNames", 
    "EXAMPLE_DATA", 
    "Quest", 
    "QuestStatus", 
    "RequestSettings", 
    "UpdatePeriodType", 
    "WGNC_DATA_PROXY_TYPE", 
    "contexts", 
    "deepcopy", 
    "findFirst", 
    "g_wgncEvents", 
    "getClanSupplyEnabled", 
    "makeTupleByDict", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.clan_supply_provider.BaseProvider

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

### gui.clans.cache_providers.clan_supply_provider.BaseProvider._BaseProvider__isRequestingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (settings, dataObj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.BaseProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.clan_supply_provider.BaseProvider._dataNameContainer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.BaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.clan_supply_provider.BaseProvider._dataReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataName, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.BaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.clan_supply_provider.BaseProvider._fakeDataStorage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.BaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.clan_supply_provider.BaseProvider._getData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.BaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.clan_supply_provider.BaseProvider._getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.BaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.clans.cache_providers.clan_supply_provider.BaseProvider._getSettingsByDataName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.BaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.clans.cache_providers.clan_supply_provider.BaseProvider._isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.BaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.clan_supply_provider.BaseProvider._requestData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.BaseProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.clan_supply_provider.BaseProvider._updateDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataName, updater)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.BaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.clan_supply_provider.BaseProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.BaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.clan_supply_provider.BaseProvider.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.BaseProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_ClanSupplyProvider__onProxyDataItemShow", 
    "_ClanSupplyProvider__questInfoUpdater", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_dataNameContainer", 
    "_dataReceived", 
    "_fakeDataStorage", 
    "_getSettings", 
    "_isEnabled", 
    "getProgressionProgress", 
    "getProgressionSettings", 
    "getQuestsInfo", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.clans.cache_providers.base_provider.BaseProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider._ClanSupplyProvider__onProxyDataItemShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider._ClanSupplyProvider__questInfoUpdater

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cachedData, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider._dataNameContainer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider._dataReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataName, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider._fakeDataStorage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider._getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider._isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider.getProgressionProgress

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider.getProgressionSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Resources and Configuration

### gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider.getQuestsInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.clan_supply_provider.DataNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "PROGRESSION_PROGRESS", 
    "PROGRESSION_SETTINGS", 
    "QUESTS_INFO", 
    "QUESTS_INFO_POST"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.clan_supply_provider.Quest

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Quest(name, level, current_progress, required_progress, status, conditions, rewards)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "conditions", 
    "current_progress", 
    "level", 
    "name", 
    "required_progress", 
    "rewards", 
    "status"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.clans.cache_providers.clan_supply_provider.Quest._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.Quest"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.clan_supply_provider.Quest._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Quest object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.Quest"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.clan_supply_provider.Quest._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Quest object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.Quest"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.clan_supply_provider.Quest.conditions

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.Quest"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.clan_supply_provider.Quest.current_progress

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.Quest"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.clan_supply_provider.Quest.level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.Quest"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.clan_supply_provider.Quest.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.Quest"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.clan_supply_provider.Quest.required_progress

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.Quest"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.clan_supply_provider.Quest.rewards

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.Quest"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.clans.cache_providers.clan_supply_provider.Quest.status

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.Quest"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.clan_supply_provider.QuestStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "COMPLETE", 
    "INCOMPLETE", 
    "REWARD_AVAILABLE", 
    "REWARD_PENDING"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.clan_supply_provider.RequestSettings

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

### gui.clans.cache_providers.clan_supply_provider.RequestSettings._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.RequestSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.clan_supply_provider.RequestSettings._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new RequestSettings object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.RequestSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.clan_supply_provider.RequestSettings._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new RequestSettings object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.RequestSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.clan_supply_provider.RequestSettings.context

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.RequestSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.clans.cache_providers.clan_supply_provider.RequestSettings.isCached

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.RequestSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.clan_supply_provider.RequestSettings.updateKwargs

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.RequestSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.clan_supply_provider.RequestSettings.updatePeriodType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.RequestSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.clans.cache_providers.clan_supply_provider.UpdatePeriodType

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

### gui.clans.cache_providers.clan_supply_provider.UpdatePeriodType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.clans.cache_providers.clan_supply_provider.UpdatePeriodType"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.clan_supply_provider.WGNC_DATA_PROXY_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "BECOME_RECRUITER", 
    "CLAN_APP", 
    "CLAN_APP_ACCEPTED", 
    "CLAN_APP_ACCEPTED_FOR_MEMBERS", 
    "CLAN_APP_DECLINED", 
    "CLAN_APP_DECLINED_FOR_MEMBERS", 
    "CLAN_INVITE", 
    "CLAN_INVITES_CREATED", 
    "CLAN_INVITE_ACCEPTED", 
    "CLAN_INVITE_DECLINED", 
    "CLAN_SUPPLY_QUEST_UPDATE", 
    "INTEGRATED_AUCTION_RATE_BELOW_COMPETITIVE", 
    "INTEGRATED_AUCTION_RATE_ERROR", 
    "INTEGRATED_AUCTION_RATE_LOST", 
    "MAPBOX_EVENT_ENDED_NOTIFICATION", 
    "MAPBOX_EVENT_STARTED_NOTIFICATION", 
    "MAPBOX_REWARD_RECEIVED_NOTIFICATION", 
    "MAPBOX_SURVEY_AVAILABLE_NOTIFICATION", 
    "PAYMENT_METHOD_CHANGE_NOTIFICATION", 
    "SHOW_IN_BROWSER", 
    "SHOW_PROMO_TEASER", 
    "SHOW_REFERRAL_WINDOW", 
    "UNDEFINED", 
    "UPDATE_CLAN_NOTIFICATION", 
    "UPDATE_REFERRAL_BUBBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.clan_supply_provider.deepcopy

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.clan_supply_provider.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.clan_supply_provider.getClanSupplyEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.clans.cache_providers.clan_supply_provider.makeTupleByDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ntClass, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.clans.cache_providers.clan_supply_provider.UpdatePeriodType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.clans.cache_providers.clan_supply_provider.UpdatePeriodType - **DECLARES_METHOD** -> gui.clans.cache_providers.clan_supply_provider.UpdatePeriodType._member_type_ (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider - **IMPORTS** -> gui.wgcg.clan_supply.contexts (Runtime module namespace reference)
- gui.clans.cache_providers.clan_supply_provider.DataNames - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.cache_providers.clan_supply_provider.RequestSettings - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.cache_providers.clan_supply_provider.RequestSettings - **DECLARES_PROPERTY** -> gui.clans.cache_providers.clan_supply_provider.RequestSettings.updatePeriodType (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.RequestSettings - **DECLARES_METHOD** -> gui.clans.cache_providers.clan_supply_provider.RequestSettings._make (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.RequestSettings - **DECLARES_PROPERTY** -> gui.clans.cache_providers.clan_supply_provider.RequestSettings.isCached (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.RequestSettings - **DECLARES_METHOD** -> gui.clans.cache_providers.clan_supply_provider.RequestSettings._replace (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.RequestSettings - **DECLARES_METHOD** -> gui.clans.cache_providers.clan_supply_provider.RequestSettings._asdict (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.RequestSettings - **DECLARES_PROPERTY** -> gui.clans.cache_providers.clan_supply_provider.RequestSettings.updateKwargs (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.RequestSettings - **DECLARES_PROPERTY** -> gui.clans.cache_providers.clan_supply_provider.RequestSettings.context (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider - **INHERITS** -> gui.clans.cache_providers.base_provider.BaseProvider (Runtime class __bases__)
- gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider - **DECLARES_PROPERTY** -> gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider._isEnabled (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider.stop (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider._ClanSupplyProvider__onProxyDataItemShow (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider.getQuestsInfo (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider.getProgressionProgress (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider - **DECLARES_PROPERTY** -> gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider._fakeDataStorage (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider.start (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider._dataReceived (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider.getProgressionSettings (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider._getSettings (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider - **DECLARES_PROPERTY** -> gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider._dataNameContainer (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.clan_supply_provider.ClanSupplyProvider._ClanSupplyProvider__questInfoUpdater (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.clans.cache_providers.clan_supply_provider.WGNC_DATA_PROXY_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.clans.cache_providers.clan_supply_provider.Quest - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.clans.cache_providers.clan_supply_provider.Quest - **DECLARES_PROPERTY** -> gui.clans.cache_providers.clan_supply_provider.Quest.status (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.Quest - **DECLARES_PROPERTY** -> gui.clans.cache_providers.clan_supply_provider.Quest.rewards (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.Quest - **DECLARES_METHOD** -> gui.clans.cache_providers.clan_supply_provider.Quest._make (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.Quest - **DECLARES_PROPERTY** -> gui.clans.cache_providers.clan_supply_provider.Quest.current_progress (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.Quest - **DECLARES_METHOD** -> gui.clans.cache_providers.clan_supply_provider.Quest._replace (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.Quest - **DECLARES_METHOD** -> gui.clans.cache_providers.clan_supply_provider.Quest._asdict (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.Quest - **DECLARES_PROPERTY** -> gui.clans.cache_providers.clan_supply_provider.Quest.name (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.Quest - **DECLARES_PROPERTY** -> gui.clans.cache_providers.clan_supply_provider.Quest.level (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.Quest - **DECLARES_PROPERTY** -> gui.clans.cache_providers.clan_supply_provider.Quest.conditions (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.Quest - **DECLARES_PROPERTY** -> gui.clans.cache_providers.clan_supply_provider.Quest.required_progress (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.BaseProvider - **INHERITS** -> gui.clans.cache_providers.base_provider.IBaseProvider (Runtime class __bases__)
- gui.clans.cache_providers.clan_supply_provider.BaseProvider - **DECLARES_PROPERTY** -> gui.clans.cache_providers.clan_supply_provider.BaseProvider._isEnabled (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.BaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.clan_supply_provider.BaseProvider._getSettings (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.BaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.clan_supply_provider.BaseProvider.stop (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.BaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.clan_supply_provider.BaseProvider._dataReceived (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.BaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.clan_supply_provider.BaseProvider._updateDataCache (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.BaseProvider - **DECLARES_PROPERTY** -> gui.clans.cache_providers.clan_supply_provider.BaseProvider._dataNameContainer (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.BaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.clan_supply_provider.BaseProvider._BaseProvider__isRequestingAvailable (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.BaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.clan_supply_provider.BaseProvider._getData (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.BaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.clan_supply_provider.BaseProvider._getSettingsByDataName (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.BaseProvider - **DECLARES_PROPERTY** -> gui.clans.cache_providers.clan_supply_provider.BaseProvider._fakeDataStorage (Runtime property descriptor)
- gui.clans.cache_providers.clan_supply_provider.BaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.clan_supply_provider.BaseProvider.start (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider.BaseProvider - **DECLARES_METHOD** -> gui.clans.cache_providers.clan_supply_provider.BaseProvider._requestData (Runtime class dictionary)
- gui.clans.cache_providers.clan_supply_provider - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.clans.cache_providers.clan_supply_provider.QuestStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)