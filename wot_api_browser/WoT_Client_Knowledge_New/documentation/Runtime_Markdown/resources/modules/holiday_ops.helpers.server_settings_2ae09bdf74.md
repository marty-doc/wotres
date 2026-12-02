# holiday_ops.helpers.server_settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Resources and Configuration
- **Identifier:** REPL://module/holiday_ops.helpers.server_settings
- **Objects:** 140
- **Updated:** 2026-12-02 11:19:47

## Objects

### holiday_ops.helpers.server_settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/helpers/server_settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "BattleBonusesConfig", 
    "BattleBonusesConsts", 
    "CelebrityConfig", 
    "CelebrityConsts", 
    "Event", 
    "EventManager", 
    "GeneralConfig", 
    "GeneralConsts", 
    "GiftMachineConfig", 
    "GiftMachineConsts", 
    "GuestsQuestsConfig", 
    "GuestsQuestsConsts", 
    "HO_CONFIG_NAME", 
    "HolidayOpsServerSettings", 
    "ILobbyContext", 
    "MarketplaceConfig", 
    "MarketplaceConsts", 
    "MasteryChallengeRewardConfig", 
    "MasteryChallengeRewardConsts", 
    "ObjectsConfig", 
    "ObjectsConsts", 
    "PiggyBankConfig", 
    "PiggyBankConsts", 
    "ResourceCollectingConfig", 
    "ResourceCollectingConsts", 
    "SackOwnerConfig", 
    "SackOwnerConsts", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.BattleBonusesConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_config", 
    "getBonusesByType", 
    "getBonusesChoiceByType", 
    "getCurrencyBonuses", 
    "getDependencies", 
    "getXPBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.BattleBonusesConfig.getBonusesByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.BattleBonusesConfig"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.BattleBonusesConfig.getBonusesChoiceByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.BattleBonusesConfig"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.BattleBonusesConfig.getCurrencyBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.BattleBonusesConfig"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Progression and Economy

### holiday_ops.helpers.server_settings.BattleBonusesConfig.getDependencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.BattleBonusesConfig"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.BattleBonusesConfig.getXPBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.BattleBonusesConfig"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.BattleBonusesConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL_BONUSES_TYPES", 
    "APPLICABLE", 
    "BATTLE_BONUSES", 
    "BONUSES_SECTION", 
    "CHOOSABLE_BONUS_ID", 
    "CHOOSABLE_BONUS_NAME", 
    "CONFIG_NAME", 
    "CURRENCY_BONUSES", 
    "DEPENDENCIES", 
    "HO_CREDITS_FACTOR", 
    "HO_FREE_XP_FACTOR", 
    "HO_TANKMEN_XP_FACTOR", 
    "HO_XP_FACTOR", 
    "LEVEL_ERROR", 
    "VEHICLE_ERROR", 
    "XP_BONUSES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.CelebrityConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_config", 
    "getQuestCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.CelebrityConfig.getQuestCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.CelebrityConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, XML and Game Configuration

### holiday_ops.helpers.server_settings.CelebrityConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CONFIG_NAME", 
    "QUEST_COUNT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, XML and Game Configuration

### holiday_ops.helpers.server_settings.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.Event"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, XML and Game Configuration

### holiday_ops.helpers.server_settings.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, XML and Game Configuration

### holiday_ops.helpers.server_settings.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.EventManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, XML and Game Configuration

### holiday_ops.helpers.server_settings.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.server_settings.EventManager"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.EventManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, XML and Game Configuration

### holiday_ops.helpers.server_settings.GeneralConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "calculateAtmosphereLevel", 
    "calculateInitialValueByReceived", 
    "calculateLevelByPoints", 
    "calculateReceivedValueByInitial", 
    "getAtmosphereLevelLimits", 
    "getAtmosphereProgress", 
    "getEventEndTime", 
    "getEventStartTime", 
    "getFriendServiceEnabled", 
    "getFriendServiceRequestDelay", 
    "getHangarNameRerollToken", 
    "getHangarNameSetToken", 
    "getMaxLevelLimit", 
    "getMaxNameDescriptionID", 
    "getMaxNameTitleID", 
    "getRandomNameIDs", 
    "getResourceConverterCoefficients", 
    "getSurpriseToken", 
    "getTokenExpiryTime", 
    "makeHangarNameMask", 
    "parseHangarNameMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.GeneralConfig.calculateAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, atmPoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.GeneralConfig.calculateInitialValueByReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, receivedValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.GeneralConfig.calculateLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalPoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.GeneralConfig.calculateReceivedValueByInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, initialValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.GeneralConfig.getAtmosphereLevelLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.GeneralConfig.getAtmosphereProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalPoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.GeneralConfig.getEventEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, XML and Game Configuration

### holiday_ops.helpers.server_settings.GeneralConfig.getEventStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, XML and Game Configuration

### holiday_ops.helpers.server_settings.GeneralConfig.getFriendServiceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication, XML and Game Configuration

### holiday_ops.helpers.server_settings.GeneralConfig.getFriendServiceRequestDelay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### holiday_ops.helpers.server_settings.GeneralConfig.getHangarNameRerollToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, XML and Game Configuration

### holiday_ops.helpers.server_settings.GeneralConfig.getHangarNameSetToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, XML and Game Configuration

### holiday_ops.helpers.server_settings.GeneralConfig.getMaxLevelLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.GeneralConfig.getMaxNameDescriptionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.GeneralConfig.getMaxNameTitleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.GeneralConfig.getRandomNameIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.GeneralConfig.getResourceConverterCoefficients

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig"
}

### holiday_ops.helpers.server_settings.GeneralConfig.getSurpriseToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.GeneralConfig.getTokenExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.GeneralConfig.makeHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (titleID, descriptionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, XML and Game Configuration

### holiday_ops.helpers.server_settings.GeneralConfig.parseHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (hangarNameMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.GeneralConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, XML and Game Configuration

### holiday_ops.helpers.server_settings.GeneralConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ATMOSPHERE_LEVEL_LIMITS", 
    "CONFIG_NAME", 
    "EVENT_END_TIME", 
    "EVENT_START_TIME", 
    "FRIEND_SERVICE_ENABLED", 
    "FRIEND_SERVICE_REQUEST_DELAY", 
    "HANGAR_NAME_REROLL_TOKEN", 
    "HANGAR_NAME_SET_TOKEN", 
    "MAX_NAME_DESCRIPTION_ID", 
    "MAX_NAME_TITLE_ID", 
    "RESOURCE_CONVERTER_COEFFICIENTS", 
    "SURPRISE_TOKEN", 
    "TOKEN_EXPIRY_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.GiftMachineConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_config", 
    "checkDependencies", 
    "getCoinID", 
    "getCoinPrice", 
    "getCoinType", 
    "getDependencies"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.GiftMachineConfig.checkDependencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currencyLevel, tokensCountGetter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.GiftMachineConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.GiftMachineConfig.getCoinID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.GiftMachineConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.GiftMachineConfig.getCoinPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.GiftMachineConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.GiftMachineConfig.getCoinType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.GiftMachineConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.GiftMachineConfig.getDependencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.GiftMachineConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.GiftMachineConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CONFIG_NAME", 
    "GIFT_MACHINE_COIN_ID", 
    "GIFT_MACHINE_COIN_PRICE", 
    "GIFT_MACHINE_COIN_TYPE", 
    "GIFT_MACHINE_DEPENDENCIES", 
    "LEVEL_DEPENDENCY", 
    "TOKENS_DEPENDENCY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.GuestsQuestsConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_config", 
    "getCompletedQuestsByGuest", 
    "getQuestsByGuest"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, XML and Game Configuration

### holiday_ops.helpers.server_settings.GuestsQuestsConfig.getCompletedQuestsByGuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestName, lastCompletedQuestIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.GuestsQuestsConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, XML and Game Configuration

### holiday_ops.helpers.server_settings.GuestsQuestsConfig.getQuestsByGuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.GuestsQuestsConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, XML and Game Configuration

### holiday_ops.helpers.server_settings.GuestsQuestsConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CONFIG_NAME", 
    "GUESTS", 
    "QUEST", 
    "QUEST_BONUS", 
    "QUEST_DEPENDENCIES", 
    "QUEST_ID", 
    "QUEST_PRICE", 
    "QUEST_REWARDS", 
    "TOKEN", 
    "TOKENS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, XML and Game Configuration

### holiday_ops.helpers.server_settings.HO_CONFIG_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ho_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_HolidayOpsServerSettings__getHOConfig", 
    "_HolidayOpsServerSettings__lobbyContext", 
    "_HolidayOpsServerSettings__onServerSettingsChanged", 
    "_HolidayOpsServerSettings__setInitialValues", 
    "_HolidayOpsServerSettings__update", 
    "fini", 
    "getBattleBonusConfig", 
    "getCelebrityConfig", 
    "getGeneralConfig", 
    "getGiftMachineConfig", 
    "getGuestsQuestsConfig", 
    "getMarketplaceConfig", 
    "getMasteryChallengeRewardConfig", 
    "getObjectsConfig", 
    "getPiggyBank", 
    "getResourceCollectingConfig", 
    "getSackOwnerConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings._HolidayOpsServerSettings__getHOConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, configName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings._HolidayOpsServerSettings__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings._HolidayOpsServerSettings__setInitialValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings._HolidayOpsServerSettings__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getBattleBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getCelebrityConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getGeneralConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getGiftMachineConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getGuestsQuestsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, XML and Game Configuration

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getMarketplaceConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getMasteryChallengeRewardConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy, XML and Game Configuration

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getObjectsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getPiggyBank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getResourceCollectingConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings"
}

### holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getSackOwnerConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.HolidayOpsServerSettings"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, XML and Game Configuration

### holiday_ops.helpers.server_settings.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, XML and Game Configuration

### holiday_ops.helpers.server_settings.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, XML and Game Configuration

### holiday_ops.helpers.server_settings.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, XML and Game Configuration

### holiday_ops.helpers.server_settings.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, XML and Game Configuration

### holiday_ops.helpers.server_settings.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, XML and Game Configuration

### holiday_ops.helpers.server_settings.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, XML and Game Configuration

### holiday_ops.helpers.server_settings.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, XML and Game Configuration

### holiday_ops.helpers.server_settings.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, XML and Game Configuration

### holiday_ops.helpers.server_settings.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Equipment and Consumables, Localization and Text

### holiday_ops.helpers.server_settings.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### holiday_ops.helpers.server_settings.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, Equipment and Consumables, Localization and Text

### holiday_ops.helpers.server_settings.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Equipment and Consumables, Localization and Text

### holiday_ops.helpers.server_settings.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, XML and Game Configuration

### holiday_ops.helpers.server_settings.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, XML and Game Configuration

### holiday_ops.helpers.server_settings.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, XML and Game Configuration

### holiday_ops.helpers.server_settings.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, XML and Game Configuration

### holiday_ops.helpers.server_settings.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, XML and Game Configuration

### holiday_ops.helpers.server_settings.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, XML and Game Configuration

### holiday_ops.helpers.server_settings.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, XML and Game Configuration

### holiday_ops.helpers.server_settings.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, XML and Game Configuration

### holiday_ops.helpers.server_settings.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, XML and Game Configuration

### holiday_ops.helpers.server_settings.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, XML and Game Configuration

### holiday_ops.helpers.server_settings.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, XML and Game Configuration

### holiday_ops.helpers.server_settings.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, XML and Game Configuration

### holiday_ops.helpers.server_settings.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Localization and Text

### holiday_ops.helpers.server_settings.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, XML and Game Configuration

### holiday_ops.helpers.server_settings.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, XML and Game Configuration

### holiday_ops.helpers.server_settings.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, XML and Game Configuration

### holiday_ops.helpers.server_settings.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, XML and Game Configuration

### holiday_ops.helpers.server_settings.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, XML and Game Configuration

### holiday_ops.helpers.server_settings.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, XML and Game Configuration

### holiday_ops.helpers.server_settings.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### holiday_ops.helpers.server_settings.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, XML and Game Configuration

### holiday_ops.helpers.server_settings.MarketplaceConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_config", 
    "getCategory", 
    "getCategoryByID", 
    "getCategoryByName", 
    "getCategoryItem", 
    "getCategoryItems", 
    "getCategoryNameByID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.MarketplaceConfig.getCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, categoryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.MarketplaceConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.MarketplaceConfig.getCategoryByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, categoryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.MarketplaceConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.MarketplaceConfig.getCategoryByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, categoryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.MarketplaceConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.MarketplaceConfig.getCategoryItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, categoryID, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.MarketplaceConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.MarketplaceConfig.getCategoryItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, categoryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.MarketplaceConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.MarketplaceConfig.getCategoryNameByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, categoryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.MarketplaceConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.MarketplaceConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTIONS", 
    "BUY_REWARDS", 
    "CATEGORY_ITEMS", 
    "CATEGORY_NAME", 
    "CHECK_PREV_HO_LEVEL", 
    "CONFIG_NAME", 
    "ITEM_ACTIONS", 
    "ITEM_ID", 
    "ITEM_PRICE", 
    "ITEM_REWARDS", 
    "REWARD_DISCOUNT", 
    "REWARD_SKIP_DUPLICATE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.MasteryChallengeRewardConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_config", 
    "getPrice", 
    "isPurchasable"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy, XML and Game Configuration

### holiday_ops.helpers.server_settings.MasteryChallengeRewardConfig.getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.MasteryChallengeRewardConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy, XML and Game Configuration

### holiday_ops.helpers.server_settings.MasteryChallengeRewardConfig.isPurchasable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.MasteryChallengeRewardConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy, XML and Game Configuration

### holiday_ops.helpers.server_settings.MasteryChallengeRewardConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CONFIG_NAME", 
    "PRICE", 
    "PURCHASABLE", 
    "REWARD_INFO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy, XML and Game Configuration

### holiday_ops.helpers.server_settings.ObjectsConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getObjectByID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.ObjectsConfig.getObjectByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ObjectsConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.ObjectsConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CONFIG_NAME", 
    "OBJECTS", 
    "OBJECT_LEVELS", 
    "OBJECT_LEVEL_ID", 
    "OBJECT_LEVEL_POINTS", 
    "OBJECT_LEVEL_PRICE", 
    "OBJECT_LEVEL_TOKEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.PiggyBankConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_config", 
    "getItemByIndex", 
    "getItems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.PiggyBankConfig.getItemByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.PiggyBankConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.PiggyBankConfig.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.PiggyBankConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.PiggyBankConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CONFIG_NAME", 
    "DEPENDENCIES", 
    "ID", 
    "ITEM", 
    "ITEMS", 
    "REWARDS", 
    "TOKEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.ResourceCollectingConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getCollectingDescriptorByIndex", 
    "getCollectingDescriptors", 
    "getCollectingNotifyTimeout", 
    "getFriendResources", 
    "getNextCollectingDescriptor", 
    "getNoFriendsNotifyTimeout"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.server_settings.ResourceCollectingConfig.getCollectingDescriptorByIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ResourceCollectingConfig"
}

**Additional Topics:** XML and Game Configuration

### holiday_ops.helpers.server_settings.ResourceCollectingConfig.getCollectingDescriptors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ResourceCollectingConfig"
}

**Additional Topics:** XML and Game Configuration

### holiday_ops.helpers.server_settings.ResourceCollectingConfig.getCollectingNotifyTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ResourceCollectingConfig"
}

### holiday_ops.helpers.server_settings.ResourceCollectingConfig.getFriendResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ResourceCollectingConfig"
}

### holiday_ops.helpers.server_settings.ResourceCollectingConfig.getNextCollectingDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, activeIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ResourceCollectingConfig"
}

**Additional Topics:** XML and Game Configuration

### holiday_ops.helpers.server_settings.ResourceCollectingConfig.getNoFriendsNotifyTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.ResourceCollectingConfig"
}

### holiday_ops.helpers.server_settings.ResourceCollectingConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "COLLECTINGS", 
    "COLLECTING_ID", 
    "CONFIG_NAME", 
    "COOLDOWN", 
    "FRIEND_RESOURCES", 
    "NOTIFY_NO_FRIENDS_TIMEOUT", 
    "NOTIFY_TIMEOUT", 
    "RESOURCES", 
    "RESOURCES_COLLECTING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.SackOwnerConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_config", 
    "_getLevelOrNone", 
    "getLevelBonuses", 
    "getLevelLootboxCategory", 
    "getLevelPrice", 
    "getLevelToys", 
    "getLevels", 
    "getTokenName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.SackOwnerConfig._getLevelOrNone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.SackOwnerConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.SackOwnerConfig.getLevelBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.SackOwnerConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.SackOwnerConfig.getLevelLootboxCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.SackOwnerConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.SackOwnerConfig.getLevelPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.SackOwnerConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.SackOwnerConfig.getLevelToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.SackOwnerConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.SackOwnerConfig.getLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.SackOwnerConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.SackOwnerConfig.getTokenName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.server_settings.SackOwnerConfig"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings.SackOwnerConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CONFIG_NAME", 
    "LEVEL", 
    "LEVELS", 
    "LEVEL_BONUSES", 
    "LEVEL_LOOTBOX", 
    "LEVEL_PRICE", 
    "LEVEL_TOY", 
    "LEVEL_TOYS", 
    "LEVEL_TOY_ID", 
    "LEVEL_TOY_SLOT_ID", 
    "TOKEN_NAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, XML and Game Configuration

### holiday_ops.helpers.server_settings._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Logging and Diagnostics, XML and Game Configuration

## Relationships

- holiday_ops.helpers.server_settings.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.getCredentials (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.getRegionCode (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.getServerSettings (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_PROPERTY** -> holiday_ops.helpers.server_settings.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.isAccountComplete (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.getPeripheryName (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.setCredentials (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.update (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.setServerSettings (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.setAccountComplete (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.getBattlesCount (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.clear (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.getGuiCtx (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_PROPERTY** -> holiday_ops.helpers.server_settings.ILobbyContext.collectUiStats (Runtime property descriptor)
- holiday_ops.helpers.server_settings.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.helpers.server_settings.BattleBonusesConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.BattleBonusesConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.BattleBonusesConfig.getXPBonuses (Runtime class dictionary)
- holiday_ops.helpers.server_settings.BattleBonusesConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.BattleBonusesConfig.getDependencies (Runtime class dictionary)
- holiday_ops.helpers.server_settings.BattleBonusesConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.BattleBonusesConfig.getBonusesChoiceByType (Runtime class dictionary)
- holiday_ops.helpers.server_settings.BattleBonusesConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.BattleBonusesConfig.getCurrencyBonuses (Runtime class dictionary)
- holiday_ops.helpers.server_settings.BattleBonusesConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.BattleBonusesConfig.getBonusesByType (Runtime class dictionary)
- holiday_ops.helpers.server_settings.MasteryChallengeRewardConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.GuestsQuestsConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.GuestsQuestsConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.GuestsQuestsConfig.getCompletedQuestsByGuest (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GuestsQuestsConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.GuestsQuestsConfig.getQuestsByGuest (Runtime class dictionary)
- holiday_ops.helpers.server_settings - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.helpers.server_settings.ObjectsConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.CelebrityConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.GeneralConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.PiggyBankConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.ResourceCollectingConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.GiftMachineConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.GiftMachineConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.GiftMachineConfig.getCoinType (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GiftMachineConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.GiftMachineConfig.getCoinPrice (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GiftMachineConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.GiftMachineConfig.getDependencies (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GiftMachineConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.GiftMachineConfig.getCoinID (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GiftMachineConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.GiftMachineConfig.checkDependencies (Runtime class dictionary)
- holiday_ops.helpers.server_settings.BattleBonusesConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.ObjectsConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.ObjectsConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ObjectsConfig.getObjectByID (Runtime class dictionary)
- holiday_ops.helpers.server_settings - **IMPORTS** -> logging (Runtime module namespace reference)
- holiday_ops.helpers.server_settings.MasteryChallengeRewardConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.MasteryChallengeRewardConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.MasteryChallengeRewardConfig.isPurchasable (Runtime class dictionary)
- holiday_ops.helpers.server_settings.MasteryChallengeRewardConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.MasteryChallengeRewardConfig.getPrice (Runtime class dictionary)
- holiday_ops.helpers.server_settings.CelebrityConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.CelebrityConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.CelebrityConfig.getQuestCount (Runtime class dictionary)
- holiday_ops.helpers.server_settings.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.EventManager - **DECLARES_PROPERTY** -> holiday_ops.helpers.server_settings.EventManager.hasAnyListener (Runtime property descriptor)
- holiday_ops.helpers.server_settings.EventManager - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.EventManager.clear (Runtime class dictionary)
- holiday_ops.helpers.server_settings.EventManager - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.EventManager.register (Runtime class dictionary)
- holiday_ops.helpers.server_settings.SackOwnerConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.GuestsQuestsConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.helpers.server_settings.MarketplaceConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.MarketplaceConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.MarketplaceConfig.getCategory (Runtime class dictionary)
- holiday_ops.helpers.server_settings.MarketplaceConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.MarketplaceConfig.getCategoryItems (Runtime class dictionary)
- holiday_ops.helpers.server_settings.MarketplaceConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.MarketplaceConfig.getCategoryByName (Runtime class dictionary)
- holiday_ops.helpers.server_settings.MarketplaceConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.MarketplaceConfig.getCategoryByID (Runtime class dictionary)
- holiday_ops.helpers.server_settings.MarketplaceConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.MarketplaceConfig.getCategoryNameByID (Runtime class dictionary)
- holiday_ops.helpers.server_settings.MarketplaceConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.MarketplaceConfig.getCategoryItem (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ResourceCollectingConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.ResourceCollectingConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ResourceCollectingConfig.getNoFriendsNotifyTimeout (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ResourceCollectingConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ResourceCollectingConfig.getCollectingNotifyTimeout (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ResourceCollectingConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ResourceCollectingConfig.getNextCollectingDescriptor (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ResourceCollectingConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ResourceCollectingConfig.getCollectingDescriptorByIndex (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ResourceCollectingConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ResourceCollectingConfig.getFriendResources (Runtime class dictionary)
- holiday_ops.helpers.server_settings.ResourceCollectingConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.ResourceCollectingConfig.getCollectingDescriptors (Runtime class dictionary)
- holiday_ops.helpers.server_settings.PiggyBankConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.PiggyBankConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.PiggyBankConfig.getItemByIndex (Runtime class dictionary)
- holiday_ops.helpers.server_settings.PiggyBankConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.PiggyBankConfig.getItems (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GiftMachineConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.MarketplaceConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getResourceCollectingConfig (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getMasteryChallengeRewardConfig (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.HolidayOpsServerSettings.fini (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getPiggyBank (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getMarketplaceConfig (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getGuestsQuestsConfig (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.HolidayOpsServerSettings._HolidayOpsServerSettings__onServerSettingsChanged (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getObjectsConfig (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.HolidayOpsServerSettings._HolidayOpsServerSettings__update (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getBattleBonusConfig (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.HolidayOpsServerSettings._HolidayOpsServerSettings__setInitialValues (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getGeneralConfig (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getCelebrityConfig (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getSackOwnerConfig (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.HolidayOpsServerSettings._HolidayOpsServerSettings__getHOConfig (Runtime class dictionary)
- holiday_ops.helpers.server_settings.HolidayOpsServerSettings - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.HolidayOpsServerSettings.getGiftMachineConfig (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.GeneralConfig.calculateAtmosphereLevel (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.GeneralConfig.getMaxNameDescriptionID (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.GeneralConfig.getSurpriseToken (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.GeneralConfig.calculateReceivedValueByInitial (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.GeneralConfig.getEventEndTime (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.GeneralConfig.makeHangarNameMask (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.GeneralConfig.getRandomNameIDs (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.GeneralConfig.getMaxLevelLimit (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.GeneralConfig.getAtmosphereProgress (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.GeneralConfig.getMaxNameTitleID (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.GeneralConfig.getTokenExpiryTime (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.GeneralConfig.getEventStartTime (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.GeneralConfig.calculateInitialValueByReceived (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.GeneralConfig.parseHangarNameMask (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.GeneralConfig.getFriendServiceEnabled (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.GeneralConfig.getResourceConverterCoefficients (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.GeneralConfig.getHangarNameRerollToken (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.GeneralConfig.getFriendServiceRequestDelay (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.GeneralConfig.getHangarNameSetToken (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.GeneralConfig.getAtmosphereLevelLimits (Runtime class dictionary)
- holiday_ops.helpers.server_settings.GeneralConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.GeneralConfig.calculateLevelByPoints (Runtime class dictionary)
- holiday_ops.helpers.server_settings.SackOwnerConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.server_settings.SackOwnerConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.SackOwnerConfig.getLevels (Runtime class dictionary)
- holiday_ops.helpers.server_settings.SackOwnerConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.SackOwnerConfig.getLevelPrice (Runtime class dictionary)
- holiday_ops.helpers.server_settings.SackOwnerConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.SackOwnerConfig.getTokenName (Runtime class dictionary)
- holiday_ops.helpers.server_settings.SackOwnerConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.SackOwnerConfig.getLevelLootboxCategory (Runtime class dictionary)
- holiday_ops.helpers.server_settings.SackOwnerConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.SackOwnerConfig.getLevelToys (Runtime class dictionary)
- holiday_ops.helpers.server_settings.SackOwnerConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.SackOwnerConfig._getLevelOrNone (Runtime class dictionary)
- holiday_ops.helpers.server_settings.SackOwnerConfig - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.SackOwnerConfig.getLevelBonuses (Runtime class dictionary)
- holiday_ops.helpers.server_settings.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- holiday_ops.helpers.server_settings.Event - **DECLARES_METHOD** -> holiday_ops.helpers.server_settings.Event.clear (Runtime class dictionary)