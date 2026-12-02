# account_helpers.Stats

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.Stats
- **Objects:** 153
- **Updated:** 2026-12-02 10:57:13

## Objects

### account_helpers.Stats

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/Stats.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "AccountCommands", 
    "Currency", 
    "IEventsCache", 
    "LOG_DEBUG_DEV", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "PIGGY_BANK_PDATA_KEY", 
    "PremiumInfo", 
    "Stats", 
    "_AB_FEATURE_TEST", 
    "_ACCOUNT_STATS", 
    "_ADDITIONAL_XP_CACHE_KEY", 
    "_CACHE_DICT_STATS", 
    "_CACHE_STATS", 
    "_CHASSIS", 
    "_DICT_STATS", 
    "_ENGINE", 
    "_EQUIPMENT", 
    "_FUEL_TANK", 
    "_GROWING_SET_STATS", 
    "_GUN", 
    "_LIMITED_UI", 
    "_OPTIONALDEVICE", 
    "_PREFERRED_MAPS_KEY", 
    "_RADIO", 
    "_SHELL", 
    "_SIMPLE_VALUE_STATS", 
    "_TANKMAN", 
    "_TURRET", 
    "_VEHICLE", 
    "_checkIfNonPlayer", 
    "_get_callback_proxy", 
    "_logger", 
    "absolute_import", 
    "constants", 
    "dependency", 
    "items", 
    "logging", 
    "lrange", 
    "partial", 
    "personal_missions", 
    "pickle", 
    "synchronizeDicts", 
    "time_utils", 
    "typing", 
    "vehicles", 
    "wraps"
  ]
}

### account_helpers.Stats.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Progression and Economy

### account_helpers.Stats.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Currency"
}

**Additional Topics:** Localization and Text, Progression and Economy

### account_helpers.Stats.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Currency"
}

**Additional Topics:** Progression and Economy

### account_helpers.Stats.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Currency"
}

**Additional Topics:** Progression and Economy

### account_helpers.Stats.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### account_helpers.Stats.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers

### account_helpers.Stats.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### account_helpers.Stats.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers

### account_helpers.Stats.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers

### account_helpers.Stats.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers

### account_helpers.Stats.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### account_helpers.Stats.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### account_helpers.Stats.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers

### account_helpers.Stats.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers

### account_helpers.Stats.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### account_helpers.Stats.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers

### account_helpers.Stats.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers

### account_helpers.Stats.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Battle Logic, Events and Handlers, Missions and Objectives

### account_helpers.Stats.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers

### account_helpers.Stats.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers

### account_helpers.Stats.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers

### account_helpers.Stats.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### account_helpers.Stats.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### account_helpers.Stats.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers

### account_helpers.Stats.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers

### account_helpers.Stats.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers

### account_helpers.Stats.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers

### account_helpers.Stats.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### account_helpers.Stats.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers

### account_helpers.Stats.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers

### account_helpers.Stats.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers

### account_helpers.Stats.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### account_helpers.Stats.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### account_helpers.Stats.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers

### account_helpers.Stats.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Store and Purchases

### account_helpers.Stats.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers, Progression and Economy

### account_helpers.Stats.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### account_helpers.Stats.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### account_helpers.Stats.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### account_helpers.Stats.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### account_helpers.Stats.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### account_helpers.Stats.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### account_helpers.Stats.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, Missions and Objectives

### account_helpers.Stats.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers

### account_helpers.Stats.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers

### account_helpers.Stats.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers

### account_helpers.Stats.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers

### account_helpers.Stats.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers

### account_helpers.Stats.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### account_helpers.Stats.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### account_helpers.Stats.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Progression and Economy, Timers and Scheduling

### account_helpers.Stats.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers

### account_helpers.Stats.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers

### account_helpers.Stats.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers

### account_helpers.Stats.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers

### account_helpers.Stats.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers

### account_helpers.Stats.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### account_helpers.Stats.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers

### account_helpers.Stats.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers

### account_helpers.Stats.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Events and Handlers

### account_helpers.Stats.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.Stats.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### account_helpers.Stats.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### account_helpers.Stats.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.Stats.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### account_helpers.Stats.PIGGY_BANK_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

piggyBank

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### account_helpers.Stats.PremiumInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "activePremiumExpiryTime", 
    "activePremiumType", 
    "data", 
    "isActivePremium", 
    "isPremium", 
    "totalPremiumExpiryTime", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Store and Purchases

### account_helpers.Stats.PremiumInfo.activePremiumExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.Stats.PremiumInfo"
}

**Additional Topics:** Store and Purchases

### account_helpers.Stats.PremiumInfo.activePremiumType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.Stats.PremiumInfo"
}

**Additional Topics:** Store and Purchases

### account_helpers.Stats.PremiumInfo.data

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.Stats.PremiumInfo"
}

**Additional Topics:** Store and Purchases

### account_helpers.Stats.PremiumInfo.isActivePremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, checkPremiumType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.PremiumInfo"
}

**Additional Topics:** Store and Purchases

### account_helpers.Stats.PremiumInfo.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.Stats.PremiumInfo"
}

**Additional Topics:** Store and Purchases

### account_helpers.Stats.PremiumInfo.totalPremiumExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.Stats.PremiumInfo"
}

**Additional Topics:** Store and Purchases

### account_helpers.Stats.PremiumInfo.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawPremiumInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.PremiumInfo"
}

**Additional Topics:** Store and Purchases

### account_helpers.Stats.Stats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 62, 
  "attribute_names": [
    "_Stats__berths_onShopSynced", 
    "_Stats__completePersonalMissionQuests", 
    "_Stats__convertToFreeXP_onGetParameters", 
    "_Stats__exchange_onGetRate", 
    "_Stats__onGetCacheResponse", 
    "_Stats__onGetResponse", 
    "_Stats__premium_onGetPremCost", 
    "_Stats__slot_onShopSynced", 
    "_eventsCache", 
    "addBattlePassPoints", 
    "addExperience", 
    "addFreeAwardLists", 
    "addLootboxes", 
    "addTokens", 
    "buyBerths", 
    "buySlot", 
    "changeBRPoints", 
    "completeDailyQuest", 
    "completePersonalMission", 
    "completePersonalMissionRange", 
    "completePremiumDaily", 
    "completeQuests", 
    "completeWeeklyQuestDev", 
    "convertToFreeXP", 
    "drawFreeAwardLists", 
    "drawTokens", 
    "exchange", 
    "get", 
    "getCache", 
    "grantEntitlement", 
    "ignore", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "rerollDailyQuest", 
    "rerollDailyQuestDev", 
    "rerollWeeklyQuest", 
    "rerollWeeklyQuestDev", 
    "resetBonusQuest", 
    "resetRerollTimeout", 
    "resetWeeklyQuestsRerollTimeout", 
    "setAccount", 
    "setCurrentVehicle", 
    "setDossierField", 
    "setEpicRewardTokens", 
    "setMapsBlackList", 
    "setMoney", 
    "setPremium", 
    "setRankedInfo", 
    "synchronize", 
    "unlock", 
    "unlockAll", 
    "unlockVPPTree", 
    "updateEntitlementInTemporaryCache", 
    "updateVehiclePrestige", 
    "upgradeToPremium", 
    "weeklyQuestsNewWeek", 
    "weeklyQuestsRerollAll"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.Stats.Stats._Stats__berths_onShopSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, countPacksBerths, callback, resultID, shopRev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.Stats.Stats._Stats__completePersonalMissionQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

**Additional Topics:** Missions and Objectives

### account_helpers.Stats.Stats._Stats__convertToFreeXP_onGetParameters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescrs, xp, gold, callback, resultID, freeXPConversion, shopRev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

### account_helpers.Stats.Stats._Stats__exchange_onGetRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gold, credits, callback, resultID, exchRate, shopRev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

### account_helpers.Stats.Stats._Stats__onGetCacheResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

**Additional Topics:** Client-Server Communication

### account_helpers.Stats.Stats._Stats__onGetResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statName, callback, resultID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

**Additional Topics:** Client-Server Communication

### account_helpers.Stats.Stats._Stats__premium_onGetPremCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, days, arenaUniqueID, callback, resultID, premCost, shopRev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

**Additional Topics:** Store and Purchases

### account_helpers.Stats.Stats._Stats__slot_onShopSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, resultID, shopRev)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### account_helpers.Stats.Stats.addBattlePassPoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

**Additional Topics:** Battle Logic

### account_helpers.Stats.Stats.addExperience

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

**Additional Topics:** Progression and Economy

### account_helpers.Stats.Stats.addFreeAwardLists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

### account_helpers.Stats.Stats.addLootboxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

### account_helpers.Stats.Stats.addTokens

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

### account_helpers.Stats.Stats.buyBerths

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

### account_helpers.Stats.Stats.buySlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

### account_helpers.Stats.Stats.changeBRPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *func_args, **func_kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

### account_helpers.Stats.Stats.completeDailyQuest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

**Additional Topics:** Missions and Objectives

### account_helpers.Stats.Stats.completePersonalMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *func_args, **func_kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

**Additional Topics:** Missions and Objectives

### account_helpers.Stats.Stats.completePersonalMissionRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *func_args, **func_kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

**Additional Topics:** Missions and Objectives

### account_helpers.Stats.Stats.completePremiumDaily

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

**Additional Topics:** Store and Purchases

### account_helpers.Stats.Stats.completeQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

**Additional Topics:** Missions and Objectives

### account_helpers.Stats.Stats.completeWeeklyQuestDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

**Additional Topics:** Missions and Objectives

### account_helpers.Stats.Stats.convertToFreeXP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

### account_helpers.Stats.Stats.drawFreeAwardLists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

### account_helpers.Stats.Stats.drawTokens

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

### account_helpers.Stats.Stats.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

### account_helpers.Stats.Stats.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

### account_helpers.Stats.Stats.getCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

### account_helpers.Stats.Stats.grantEntitlement

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

### account_helpers.Stats.Stats.ignore

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.Stats.Stats"
}

### account_helpers.Stats.Stats.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

### account_helpers.Stats.Stats.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

### account_helpers.Stats.Stats.rerollDailyQuest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

**Additional Topics:** Missions and Objectives

### account_helpers.Stats.Stats.rerollDailyQuestDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

**Additional Topics:** Missions and Objectives

### account_helpers.Stats.Stats.rerollWeeklyQuest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

**Additional Topics:** Missions and Objectives

### account_helpers.Stats.Stats.rerollWeeklyQuestDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

**Additional Topics:** Missions and Objectives

### account_helpers.Stats.Stats.resetBonusQuest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

**Additional Topics:** Missions and Objectives

### account_helpers.Stats.Stats.resetRerollTimeout

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

**Additional Topics:** Timers and Scheduling

### account_helpers.Stats.Stats.resetWeeklyQuestsRerollTimeout

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

**Additional Topics:** Missions and Objectives, Timers and Scheduling

### account_helpers.Stats.Stats.setAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, account)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

### account_helpers.Stats.Stats.setCurrentVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

**Additional Topics:** Vehicles

### account_helpers.Stats.Stats.setDossierField

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

### account_helpers.Stats.Stats.setEpicRewardTokens

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

**Additional Topics:** Crew and Skills, Progression and Economy

### account_helpers.Stats.Stats.setMapsBlackList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

### account_helpers.Stats.Stats.setMoney

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

### account_helpers.Stats.Stats.setPremium

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

**Additional Topics:** Store and Purchases

### account_helpers.Stats.Stats.setRankedInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

**Additional Topics:** Battle Modes and Scenarios

### account_helpers.Stats.Stats.synchronize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isFullSync, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

**Additional Topics:** Client-Server Communication

### account_helpers.Stats.Stats.unlock

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

### account_helpers.Stats.Stats.unlockAll

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

### account_helpers.Stats.Stats.unlockVPPTree

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

### account_helpers.Stats.Stats.updateEntitlementInTemporaryCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

### account_helpers.Stats.Stats.updateVehiclePrestige

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *func_args, **func_kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

**Additional Topics:** Vehicles

### account_helpers.Stats.Stats.upgradeToPremium

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

**Additional Topics:** Store and Purchases

### account_helpers.Stats.Stats.weeklyQuestsNewWeek

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

**Additional Topics:** Missions and Objectives

### account_helpers.Stats.Stats.weeklyQuestsRerollAll

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.Stats.Stats"
}

**Additional Topics:** Missions and Objectives

### account_helpers.Stats._AB_FEATURE_TEST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

abFeatureTest

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### account_helpers.Stats._ADDITIONAL_XP_CACHE_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

_additionalXPCache

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### account_helpers.Stats._CHASSIS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicle Physics and Movement

### account_helpers.Stats._ENGINE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### account_helpers.Stats._EQUIPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### account_helpers.Stats._FUEL_TANK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### account_helpers.Stats._GUN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### account_helpers.Stats._LIMITED_UI

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

limitedUi

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### account_helpers.Stats._OPTIONALDEVICE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

9

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### account_helpers.Stats._PREFERRED_MAPS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

preferredMaps

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### account_helpers.Stats._RADIO

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### account_helpers.Stats._SHELL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Ballistics and Shells

### account_helpers.Stats._TANKMAN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### account_helpers.Stats._TURRET

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Turrets and Guns

### account_helpers.Stats._VEHICLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### account_helpers.Stats._checkIfNonPlayer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.Stats._get_callback_proxy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### account_helpers.Stats._logger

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

**Additional Topics:** Logging and Diagnostics

### account_helpers.Stats.lrange

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### account_helpers.Stats.partial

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

### account_helpers.Stats.synchronizeDicts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### account_helpers.Stats.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- account_helpers.Stats.Stats - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.synchronize (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.rerollWeeklyQuestDev (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.addTokens (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.changeBRPoints (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.unlock (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.rerollDailyQuest (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.resetWeeklyQuestsRerollTimeout (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.setEpicRewardTokens (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.setRankedInfo (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.setDossierField (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.completePremiumDaily (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.completeQuests (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats._Stats__berths_onShopSynced (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.weeklyQuestsRerollAll (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats._Stats__onGetResponse (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.setPremium (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.resetBonusQuest (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.buyBerths (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.completeDailyQuest (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.updateVehiclePrestige (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.unlockAll (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.get (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.convertToFreeXP (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.completePersonalMissionRange (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats._Stats__convertToFreeXP_onGetParameters (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.completePersonalMission (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.buySlot (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.drawFreeAwardLists (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.exchange (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats._Stats__onGetCacheResponse (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats._Stats__slot_onShopSynced (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.grantEntitlement (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.drawTokens (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.setAccount (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.addLootboxes (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.resetRerollTimeout (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats._Stats__premium_onGetPremCost (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.setMoney (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.getCache (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.unlockVPPTree (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.addFreeAwardLists (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.addBattlePassPoints (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.setCurrentVehicle (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.rerollDailyQuestDev (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.upgradeToPremium (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.rerollWeeklyQuest (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_PROPERTY** -> account_helpers.Stats.Stats.ignore (Runtime property descriptor)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.updateEntitlementInTemporaryCache (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats._Stats__completePersonalMissionQuests (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.completeWeeklyQuestDev (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.setMapsBlackList (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.addExperience (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.weeklyQuestsNewWeek (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.Stats.Stats - **DECLARES_METHOD** -> account_helpers.Stats.Stats._Stats__exchange_onGetRate (Runtime class dictionary)
- account_helpers.Stats.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.Stats.Currency - **DECLARES_METHOD** -> account_helpers.Stats.Currency.currencyExternalName (Runtime class dictionary)
- account_helpers.Stats.Currency - **DECLARES_METHOD** -> account_helpers.Stats.Currency.currencyInternalName (Runtime class dictionary)
- account_helpers.Stats.Currency - **DECLARES_METHOD** -> account_helpers.Stats.Currency.convertExternal (Runtime class dictionary)
- account_helpers.Stats - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- account_helpers.Stats.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.Stats.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.Stats.IEventsCache - **DECLARES_PROPERTY** -> account_helpers.Stats.IEventsCache.dailyQuests (Runtime property descriptor)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getGroups (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_PROPERTY** -> account_helpers.Stats.IEventsCache.prefetcher (Runtime property descriptor)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.fini (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getActiveQuests (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getAllQuests (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_PROPERTY** -> account_helpers.Stats.IEventsCache.questsProgress (Runtime property descriptor)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getCompensation (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getBattleQuests (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_PROPERTY** -> account_helpers.Stats.IEventsCache.isStarted (Runtime property descriptor)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getCurrentEvents (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.start (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getQuests (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getPremiumQuests (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getMotiveQuests (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getDailyQuests (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_PROPERTY** -> account_helpers.Stats.IEventsCache.waitForSync (Runtime property descriptor)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.stop (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getActionEntities (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getRankedQuests (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.init (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getAllEvents (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.clear (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getHiddenQuests (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getQuestByID (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getAffectedAction (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getProgressiveReward (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getRentAction (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getEvents (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getEconomicsAction (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getActions (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.update (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getPersonalMissions (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getItemAction (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getBoosterAction (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- account_helpers.Stats.IEventsCache - **DECLARES_METHOD** -> account_helpers.Stats.IEventsCache.getFutureEvents (Runtime class dictionary)
- account_helpers.Stats - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- account_helpers.Stats - **IMPORTS** -> typing (Runtime module namespace reference)
- account_helpers.Stats - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- account_helpers.Stats.PremiumInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.Stats.PremiumInfo - **DECLARES_PROPERTY** -> account_helpers.Stats.PremiumInfo.activePremiumType (Runtime property descriptor)
- account_helpers.Stats.PremiumInfo - **DECLARES_PROPERTY** -> account_helpers.Stats.PremiumInfo.isPremium (Runtime property descriptor)
- account_helpers.Stats.PremiumInfo - **DECLARES_METHOD** -> account_helpers.Stats.PremiumInfo.update (Runtime class dictionary)
- account_helpers.Stats.PremiumInfo - **DECLARES_PROPERTY** -> account_helpers.Stats.PremiumInfo.activePremiumExpiryTime (Runtime property descriptor)
- account_helpers.Stats.PremiumInfo - **DECLARES_PROPERTY** -> account_helpers.Stats.PremiumInfo.totalPremiumExpiryTime (Runtime property descriptor)
- account_helpers.Stats.PremiumInfo - **DECLARES_PROPERTY** -> account_helpers.Stats.PremiumInfo.data (Runtime property descriptor)
- account_helpers.Stats.PremiumInfo - **DECLARES_METHOD** -> account_helpers.Stats.PremiumInfo.isActivePremium (Runtime class dictionary)
- account_helpers.Stats - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- account_helpers.Stats - **IMPORTS** -> personal_missions (Runtime module namespace reference)
- account_helpers.Stats - **IMPORTS** -> constants (Runtime module namespace reference)
- account_helpers.Stats - **IMPORTS** -> logging (Runtime module namespace reference)
- account_helpers.Stats - **IMPORTS** -> items (Runtime module namespace reference)
- account_helpers.Stats - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- account_helpers.Stats - **IMPORTS** -> future.moves.pickle (Runtime module namespace reference)