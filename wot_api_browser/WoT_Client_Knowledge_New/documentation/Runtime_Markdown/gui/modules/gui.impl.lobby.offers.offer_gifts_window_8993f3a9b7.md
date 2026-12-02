# gui.impl.lobby.offers.offer_gifts_window

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.offers.offer_gifts_window
- **Objects:** 277
- **Updated:** 2026-12-02 11:12:45

## Objects

### gui.impl.lobby.offers.offer_gifts_window

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/offers/offer_gifts_window.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BONUSES_WITHOUT_COUNTER", 
    "CachePrefetchResult", 
    "Currency", 
    "GiftModel", 
    "IEventsCache", 
    "IExternalLinksController", 
    "IItemsCache", 
    "ILobbyContext", 
    "IOffersDataProvider", 
    "IOffersNovelty", 
    "OfferGiftsView", 
    "OfferGiftsWindow", 
    "OfferModel", 
    "PREMIUM_ENTITLEMENTS", 
    "R", 
    "RENT_TYPE_TO_MODEL_CONSTANT", 
    "ReceiveOfferGiftProcessor", 
    "RentType", 
    "ResMgr", 
    "STORAGE_CONSTANTS", 
    "SystemMessages", 
    "ViewImpl", 
    "ViewSettings", 
    "Waiting", 
    "WindowFlags", 
    "WindowImpl", 
    "_logger", 
    "adisp_async", 
    "adisp_process", 
    "awaitNextFrame", 
    "backport", 
    "dependency", 
    "event_dispatcher", 
    "g_playerEvents", 
    "getGfImagePath", 
    "logging", 
    "partial", 
    "time_utils"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.CachePrefetchResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "BUSY", 
    "CACHE_SYNC_TIMEOUT", 
    "CLOSED", 
    "FAIL", 
    "MGR_SYNC_TIMEOUT", 
    "RESTART", 
    "SUCCESS", 
    "WRONG_CONFIG"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.Currency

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

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Currency"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Currency"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Currency"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "RENT_TYPE_BATTLES", 
    "RENT_TYPE_NO", 
    "RENT_TYPE_TIME", 
    "RENT_TYPE_WINS", 
    "_initialize", 
    "getAvailableCount", 
    "getButtonLabel", 
    "getCount", 
    "getDescription", 
    "getHighlight", 
    "getIcon", 
    "getId", 
    "getInventoryCount", 
    "getIsDisabled", 
    "getIsNotEnoughMoney", 
    "getNationFlag", 
    "getPrice", 
    "getRentType", 
    "getRentValue", 
    "getTitle", 
    "setAvailableCount", 
    "setButtonLabel", 
    "setCount", 
    "setDescription", 
    "setHighlight", 
    "setIcon", 
    "setId", 
    "setInventoryCount", 
    "setIsDisabled", 
    "setIsNotEnoughMoney", 
    "setNationFlag", 
    "setPrice", 
    "setRentType", 
    "setRentValue", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.getAvailableCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.getButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.getHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.getInventoryCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.getIsNotEnoughMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.getRentType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.getRentValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.setAvailableCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.setButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.setCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.setHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.setInventoryCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.setIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.setIsNotEnoughMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.setNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.setPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.setRentType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.setRentValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.GiftModel.setTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.GiftModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IExternalLinksController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "externalAllowed", 
    "getURL", 
    "open"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IExternalLinksController.externalAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IExternalLinksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IExternalLinksController.getURL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, params, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IExternalLinksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IExternalLinksController.open

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IExternalLinksController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.lobby.offers.offer_gifts_window.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getAmountOfGiftsGenerated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID, mainTokenCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getAvailableOffersByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getCdnResourcePath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getOfferByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getReceivedGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.iAvailableOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.iUnlockedOffers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.isBannerSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.isCdnResourcesReady

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.isOfferAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.isOfferUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.isSynced

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IOffersNovelty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "saveAsSeen"
  ], 
  "bases": [
    "skeletons.gui.INovelty"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.IOffersNovelty.saveAsSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.IOffersNovelty"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_eventsCache", 
    "_externalBrowser", 
    "_finalize", 
    "_generateGifts", 
    "_getGiftResources", 
    "_initialize", 
    "_itemsCache", 
    "_lobbyContext", 
    "_offerItem", 
    "_offersNovelty", 
    "_offersProvider", 
    "_onBack", 
    "_onBecomeNonPlayer", 
    "_onGiftClicked", 
    "_onGiftConfirm", 
    "_onItemsCacheResync", 
    "_onLearnMore", 
    "_onLoading", 
    "_onOffersUpdated", 
    "_onServerSettingsRecync", 
    "_serverSettings", 
    "_setDynamicInfo", 
    "_viewModel", 
    "syncOfferResources"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView"
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._generateGifts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView"
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._getGiftResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gift)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView"
}

**Additional Topics:** Resources and Configuration

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView"
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._offerItem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView"
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onBack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView"
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView"
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onGiftClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView"
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onGiftConfirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView"
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onItemsCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView"
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onLearnMore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView"
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView"
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onOffersUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView"
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onServerSettingsRecync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView"
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView"
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._setDynamicInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView"
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView"
}

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView.syncOfferResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView"
}

**Additional Topics:** Resources and Configuration

### gui.impl.lobby.offers.offer_gifts_window.OfferGiftsWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.OfferModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_initialize", 
    "getBackground", 
    "getClicksCount", 
    "getDescription", 
    "getExpiration", 
    "getGiftsType", 
    "getId", 
    "getLearnMore", 
    "getName", 
    "getShowPrice", 
    "getSignImageLarge", 
    "getSignImageSmall", 
    "getTokens", 
    "getTokensIcon", 
    "gifts", 
    "onBack", 
    "onLearnMore", 
    "setBackground", 
    "setClicksCount", 
    "setDescription", 
    "setExpiration", 
    "setId", 
    "setLearnMore", 
    "setName", 
    "setShowPrice", 
    "setSignImageLarge", 
    "setSignImageSmall", 
    "setTokens", 
    "setTokensIcon"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.OfferModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.getBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.getClicksCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.getExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.getGiftsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.getLearnMore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.getShowPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.getSignImageLarge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.getSignImageSmall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.getTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.getTokensIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.gifts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.setBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.setClicksCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.setExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.setLearnMore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.setShowPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.setSignImageLarge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.setSignImageSmall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.setTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.OfferModel.setTokensIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.OfferModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.PREMIUM_ENTITLEMENTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL_TYPES", 
    "BASIC", 
    "PLUS", 
    "VIP"
  ], 
  "bases": []
}

**Additional Topics:** Store and Purchases, Equipment and Consumables

### gui.impl.lobby.offers.offer_gifts_window.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ReceiveOfferGiftProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ReceiveOfferGiftProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ReceiveOfferGiftProcessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ReceiveOfferGiftProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ReceiveOfferGiftProcessor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.impl.lobby.offers.offer_gifts_window.ReceiveOfferGiftProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ReceiveOfferGiftProcessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.RentType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLES_RENT", 
    "NO_RENT", 
    "SEASON_CYCLE_RENT", 
    "SEASON_RENT", 
    "TELECOM_RENT", 
    "TIME_RENT", 
    "WINS_RENT", 
    "WOTPLUS_RENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.STORAGE_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "BLUEPRINTS", 
    "BLUEPRINTS_VIEW", 
    "CUSTOMIZATION", 
    "CUSTOMIZATION_VIEW", 
    "FOR_SELL", 
    "FOR_SELL_VIEW", 
    "INVENTORY_TAB_ALL", 
    "INVENTORY_TAB_CONSUMABLE", 
    "INVENTORY_TAB_CREW_BOOKS", 
    "INVENTORY_TAB_EQUIPMENT", 
    "INVENTORY_TAB_MODULES", 
    "INVENTORY_TAB_SHELLS", 
    "IN_HANGAR", 
    "IN_HANGAR_ALL_VEHICLES_TAB", 
    "IN_HANGAR_RENT_VEHICLES_TAB", 
    "IN_HANGAR_RESTORE_VEHICLES_TAB", 
    "IN_HANGAR_VIEW", 
    "OFFERS", 
    "OFFERS_VIEW", 
    "PERSONAL_RESERVES", 
    "PERSONAL_RESERVES_VIEW", 
    "SESSION_TIMEOUT", 
    "STORAGE", 
    "STORAGE_CONSUMABLES_TAB", 
    "STORAGE_CREW_BOOKS_TAB", 
    "STORAGE_DEVICES_TAB", 
    "STORAGE_MODULES_TAB", 
    "STORAGE_REGULAR_ITEMS_TAB", 
    "STORAGE_SHELLS_TAB", 
    "STORAGE_VIEW", 
    "VEHICLES_TAB_ALL", 
    "VEHICLES_TAB_RENT", 
    "VEHICLES_TAB_RESTORE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.offers.offer_gifts_window.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewImpl"
}

### gui.impl.lobby.offers.offer_gifts_window.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewImpl"
}

### gui.impl.lobby.offers.offer_gifts_window.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewImpl"
}

### gui.impl.lobby.offers.offer_gifts_window.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewImpl"
}

### gui.impl.lobby.offers.offer_gifts_window.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewImpl"
}

### gui.impl.lobby.offers.offer_gifts_window.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewImpl"
}

### gui.impl.lobby.offers.offer_gifts_window.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewImpl"
}

### gui.impl.lobby.offers.offer_gifts_window.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewImpl"
}

### gui.impl.lobby.offers.offer_gifts_window.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewImpl"
}

### gui.impl.lobby.offers.offer_gifts_window.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewImpl"
}

### gui.impl.lobby.offers.offer_gifts_window.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewImpl"
}

### gui.impl.lobby.offers.offer_gifts_window.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewImpl"
}

### gui.impl.lobby.offers.offer_gifts_window.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewImpl"
}

### gui.impl.lobby.offers.offer_gifts_window.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewImpl"
}

### gui.impl.lobby.offers.offer_gifts_window.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.offers.offer_gifts_window.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewSettings"
}

### gui.impl.lobby.offers.offer_gifts_window.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewSettings"
}

### gui.impl.lobby.offers.offer_gifts_window.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewSettings"
}

### gui.impl.lobby.offers.offer_gifts_window.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewSettings"
}

### gui.impl.lobby.offers.offer_gifts_window.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewSettings"
}

### gui.impl.lobby.offers.offer_gifts_window.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.ViewSettings"
}

### gui.impl.lobby.offers.offer_gifts_window.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting"
}

### gui.impl.lobby.offers.offer_gifts_window.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.Waiting"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.WindowImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.offers.offer_gifts_window.WindowImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.awaitNextFrame

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.getGfImagePath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (imgPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Store and Purchases

### gui.impl.lobby.offers.offer_gifts_window.partial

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

**Additional Topics:** Equipment and Consumables, Store and Purchases

## Relationships

- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersNovelty - **INHERITS** -> skeletons.gui.INovelty (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.IOffersNovelty - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IOffersNovelty.saveAsSeen (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ReceiveOfferGiftProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.ReceiveOfferGiftProcessor - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ReceiveOfferGiftProcessor._successHandler (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ReceiveOfferGiftProcessor - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ReceiveOfferGiftProcessor._request (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ReceiveOfferGiftProcessor - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ReceiveOfferGiftProcessor._errorHandler (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._getGiftResources (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._finalize (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._offerItem (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onBecomeNonPlayer (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onBack (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onGiftConfirm (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView.syncOfferResources (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onGiftClicked (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._serverSettings (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onLoading (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onItemsCacheResync (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._initialize (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onServerSettingsRecync (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._generateGifts (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onLearnMore (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._onOffersUpdated (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._viewModel (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferGiftsView._setDynamicInfo (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.CachePrefetchResult - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.stop (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.update (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.fini (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.init (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.start (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.offers.offer_gifts_window - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.offers.offer_gifts_window - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.impl.lobby.offers.offer_gifts_window - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.offers.offer_gifts_window - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.impl.lobby.offers.offer_gifts_window.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.Currency - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Currency - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Currency - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gifts_window.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gifts_window.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gifts_window.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.STORAGE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.OfferGiftsWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.offers.offer_gifts_window.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gifts_window.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gifts_window.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.RentType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferModel.getTokens (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferModel.setName (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferModel.getId (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gifts_window.OfferModel.gifts (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferModel.setLearnMore (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferModel.getClicksCount (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferModel.getBackground (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferModel.setSignImageSmall (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferModel.getSignImageSmall (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferModel.getSignImageLarge (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferModel.setSignImageLarge (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferModel.getShowPrice (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferModel.getLearnMore (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferModel.setShowPrice (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferModel._initialize (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferModel.setExpiration (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferModel.getExpiration (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferModel.getGiftsType (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferModel.setBackground (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferModel.getTokensIcon (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferModel.setTokensIcon (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferModel.setId (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferModel.setClicksCount (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferModel.getName (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.OfferModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.OfferModel.setTokens (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.impl.lobby.offers.offer_gifts_window - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.offers.offer_gifts_window.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.Waiting.cancelCallback (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.Waiting.isOpened (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.Waiting.rollback (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.Waiting.show (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.Waiting.isResumeLocked (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.Waiting.snapshort (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.Waiting.close (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.Waiting.hide (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.Waiting.resume (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.Waiting.isSuspended (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.Waiting.isVisible (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.Waiting.suspend (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.Waiting.getWaiting (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.Waiting.getWaitingView (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gifts_window.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gifts_window.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gifts_window.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gifts_window.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.offers.offer_gifts_window.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel.getAvailableCount (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel.getHighlight (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel.getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel.setPrice (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel.setRentType (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel.getId (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel.getRentType (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel.setIsNotEnoughMoney (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel.setButtonLabel (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel.getPrice (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel.getInventoryCount (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel.getIsNotEnoughMoney (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel.setInventoryCount (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel.setCount (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel.setIsDisabled (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel.getCount (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel.setAvailableCount (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel.setHighlight (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel.setId (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel.getNationFlag (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel.setRentValue (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel._initialize (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel.getButtonLabel (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel.getRentValue (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.GiftModel - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.GiftModel.setNationFlag (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IExternalLinksController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.offers.offer_gifts_window.IExternalLinksController - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IExternalLinksController.getURL (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IExternalLinksController - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IExternalLinksController.externalAllowed (Runtime class dictionary)
- gui.impl.lobby.offers.offer_gifts_window.IExternalLinksController - **DECLARES_METHOD** -> gui.impl.lobby.offers.offer_gifts_window.IExternalLinksController.open (Runtime class dictionary)