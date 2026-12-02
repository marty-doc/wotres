# gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter
- **Objects:** 211
- **Updated:** 2026-12-02 11:14:08

## Objects

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/research_purchase_sub_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "ActualPrice", 
    "Currency", 
    "EVENT_BUS_SCOPE", 
    "IEventsCache", 
    "IHeroTankController", 
    "ILootBoxSystemController", 
    "IRestoreController", 
    "ITradeInController", 
    "IWalletController", 
    "ResearchPurchaseModel", 
    "ResearchPurchaseSubPresenter", 
    "SubPresenterBase", 
    "URLMacros", 
    "VehicleBuyEvent", 
    "absolute_import", 
    "adisp_process", 
    "args2params", 
    "dependency", 
    "events", 
    "factory", 
    "g_eventBus", 
    "g_techTreeDP", 
    "getPriceTypeAndValue", 
    "selectVehicleInHangar", 
    "showBlueprintView", 
    "showLootBoxBuyWindow", 
    "showLootBoxEntry", 
    "showShop", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ActualPrice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "BUY_PRICE", 
    "RENT_PRICE", 
    "RESTORE_PRICE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.Currency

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

**Additional Topics:** Progression and Economy, User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.Currency"
}

**Additional Topics:** Progression and Economy, User Interface, Localization and Text, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.Currency"
}

**Additional Topics:** Progression and Economy, User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.Currency"
}

**Additional Topics:** Progression and Economy, User Interface, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache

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

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Store and Purchases, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Progression and Economy, Events and Handlers, User Interface, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Progression and Economy, Events and Handlers, User Interface, Missions and Objectives

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "getCurrentFromBoxes", 
    "getCurrentRelatedURL", 
    "getCurrentShopUrl", 
    "getCurrentTankCD", 
    "getCurrentTankCrew", 
    "getCurrentTankStyleId", 
    "getCurrentVehicleName", 
    "getRandomTankCD", 
    "isEnabled", 
    "onInteractive", 
    "onUpdated", 
    "setDebugTankCD", 
    "setEnabled", 
    "setInteractive"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getCurrentFromBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getCurrentRelatedURL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getCurrentShopUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController"
}

**Additional Topics:** Store and Purchases, Vehicles, Entities and Components, User Interface

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getCurrentTankCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getCurrentTankCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController"
}

**Additional Topics:** Vehicles, Crew and Skills, Entities and Components, User Interface

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getCurrentTankStyleId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController"
}

**Additional Topics:** Vehicles, Vehicle Customization, Entities and Components, User Interface

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getCurrentVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getRandomTankCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.setDebugTankCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, debugTankCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Logging and Diagnostics

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.setInteractive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, interactive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "eventNames", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onBoxesAvailabilityChanged", 
    "onBoxesConfigUpdated", 
    "onBoxesCountChanged", 
    "onBoxesInfoUpdated", 
    "onBoxesUpdated", 
    "onStatusChanged", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.eventNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getActiveBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getActiveEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getActiveTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxInfoByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxesCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxesCountToGuaranteed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxesPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getPendingRerollRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController"
}

**Additional Topics:** Progression and Economy, Entities and Components, User Interface, Platform and System Integration

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, User Interface, Platform and System Integration

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.isEnoughMoneyForReroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, box)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.isLootBoxesAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.mainEntryPoint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.resetStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, User Interface, Platform and System Integration

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.setSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.useStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getDismissedTankmen", 
    "getMaxTankmenBufferLength", 
    "getTankmenBeingDeleted", 
    "getTankmenDeletedBySelling", 
    "onRestoreChangeNotify", 
    "onTankmenBufferUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Store and Purchases, Entities and Components, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController.getDismissedTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController"
}

**Additional Topics:** Store and Purchases, Vehicles, Entities and Components, User Interface

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController.getMaxTankmenBufferLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController"
}

**Additional Topics:** Store and Purchases, Vehicles, Entities and Components, User Interface

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController.getTankmenBeingDeleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController"
}

**Additional Topics:** Store and Purchases, Vehicles, Entities and Components, User Interface

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController.getTankmenDeletedBySelling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController"
}

**Additional Topics:** Store and Purchases, Vehicles, Entities and Components, User Interface

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "addTradeInPriceIfNeeded", 
    "getAllPossibleVehiclesToBuy", 
    "getAllPossibleVehiclesToSell", 
    "getConfig", 
    "getExpirationTime", 
    "getPossibleVehiclesToBuy", 
    "getSelectedVehicleToBuy", 
    "getSelectedVehicleToSell", 
    "getTradeInDiscounts", 
    "getTradeInPrice", 
    "getVehiclesToBuy", 
    "getVehiclesToSell", 
    "hasAvailableOffer", 
    "isEnabled", 
    "selectVehicleToBuy", 
    "selectVehicleToSell", 
    "validatePossibleVehicleToBuy"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.addTradeInPriceIfNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getAllPossibleVehiclesToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getAllPossibleVehiclesToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getExpirationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getPossibleVehiclesToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getSelectedVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getSelectedVehicleToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getTradeInDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getTradeInPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getVehiclesToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respectSelectedVehicleToSell)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getVehiclesToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respectSelectedVehicleToBuy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.hasAvailableOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController"
}

**Additional Topics:** Store and Purchases, Entities and Components, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.selectVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.selectVehicleToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.validatePossibleVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Security and Validation

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController.componentsStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController.isNotAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 61, 
  "attribute_names": [
    "ACTION_DESC_NOT_ENOUGH_CREDITS", 
    "ACTION_DESC_NOT_ENOUGH_XP", 
    "ACTION_DESC_PARENT_MODULE_IS_LOCKED", 
    "ACTION_DESC_RESTORE_REQUESTED", 
    "ACTION_DESC_WALLET_UNAVAILABLE", 
    "ACTION_IN_GARAGE", 
    "ACTION_PURCHASE", 
    "ACTION_PURCHASE_CAN_VIEW_IN_GARAGE", 
    "ACTION_PURCHASE_LOOTBOX", 
    "ACTION_PURCHASE_SHOP", 
    "ACTION_READY_FOR_TRADE_IN", 
    "ACTION_RESEARCH", 
    "ACTION_RESTORE", 
    "ACTION_STATE_DISABLED", 
    "ACTION_STATE_ENABLED", 
    "ACTION_TO_LOOTBOX", 
    "_initialize", 
    "getAction", 
    "getActionState", 
    "getActionStateReason", 
    "getBlueprintFragments", 
    "getBlueprintTotal", 
    "getCanTradeIn", 
    "getCombatXp", 
    "getCooldownTimeLeft", 
    "getCurrency", 
    "getElite", 
    "getFreeXp", 
    "getNotInShopVehicle", 
    "getOldPrice", 
    "getPremium", 
    "getPrice", 
    "getPriceDiscount", 
    "getPromoFinishTime", 
    "getPromoTitle", 
    "getTimeLeft", 
    "onAction", 
    "onBlueprint", 
    "setAction", 
    "setActionState", 
    "setActionStateReason", 
    "setBlueprintFragments", 
    "setBlueprintTotal", 
    "setCanTradeIn", 
    "setCombatXp", 
    "setCooldownTimeLeft", 
    "setCurrency", 
    "setElite", 
    "setFreeXp", 
    "setNotInShopVehicle", 
    "setOldPrice", 
    "setPremium", 
    "setPrice", 
    "setPriceDiscount", 
    "setPromoFinishTime", 
    "setPromoTitle", 
    "setTimeLeft"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getActionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getActionStateReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getBlueprintFragments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getBlueprintTotal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getCanTradeIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getCombatXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getCooldownTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, User Interface, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getFreeXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getNotInShopVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Store and Purchases, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getOldPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Store and Purchases, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getPriceDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getPromoFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getPromoTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setActionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setActionStateReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setBlueprintFragments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setBlueprintTotal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setCanTradeIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setCombatXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setCooldownTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Progression and Economy, Battle Modes and Scenarios, User Interface, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setElite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setFreeXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setNotInShopVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Store and Purchases, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setOldPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Store and Purchases, Battle Modes and Scenarios, User Interface, Progression and Economy

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setPriceDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setPromoFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setPromoTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_ResearchPurchaseSubPresenter__fillResearchPurchase", 
    "_ResearchPurchaseSubPresenter__fillViewModel", 
    "_ResearchPurchaseSubPresenter__isHeroTank", 
    "_ResearchPurchaseSubPresenter__onAction", 
    "_ResearchPurchaseSubPresenter__onLBStatusChanged", 
    "_ResearchPurchaseSubPresenter__onRestoreChanged", 
    "_ResearchPurchaseSubPresenter__onShowBlueprint", 
    "_ResearchPurchaseSubPresenter__onSyncCompleted", 
    "_ResearchPurchaseSubPresenter__onTradeInVehicleToSellSelected", 
    "_ResearchPurchaseSubPresenter__onWalletStatusChanged", 
    "_ResearchPurchaseSubPresenter__promo", 
    "_ResearchPurchaseSubPresenter__purchaseHeroTank", 
    "_ResearchPurchaseSubPresenter__setActionState", 
    "_eventsCache", 
    "_getEvents", 
    "_getListeners", 
    "_heroTanks", 
    "_lootBoxesCtrl", 
    "_restores", 
    "_tradeIn", 
    "_wallet", 
    "initialize", 
    "setVehicleHubCtx", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubPresenterBase"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__fillResearchPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__isHeroTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter"
}

**Additional Topics:** Vehicles, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onLBStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onRestoreChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter"
}

**Additional Topics:** Store and Purchases, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onShowBlueprint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter"
}

**Additional Topics:** Client-Server Communication, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onTradeInVehicleToSellSelected

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onWalletStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__promo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__purchaseHeroTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter"
}

**Additional Topics:** Vehicles, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__setActionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionState, actionStateReason, veh, vehPrice, currency, money, shop, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vhCtx, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter.setVehicleHubCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vhCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_SubPresenterBase__vhCtx", 
    "_itemsCache", 
    "currentVehicle", 
    "initialize", 
    "setVehicleHubCtx", 
    "vehicleHubCtx"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase.currentVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vhCtx, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase.setVehicleHubCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vhCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase.vehicleHubCtx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_URLMacros__MACROS_PREFIX", 
    "_getUserMacrosName", 
    "_replace", 
    "clear", 
    "hasMarcos", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros._getUserMacrosName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, macros)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros.hasMarcos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.VehicleBuyEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "VEHICLE_SELECTED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.getPriceTypeAndValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.selectVehicleInHangar

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy, Store and Purchases

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.showBlueprintView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.showLootBoxBuyWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.showLootBoxEntry

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.showShop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases, User Interface, Progression and Economy, Vehicles

## Relationships

- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros.parse (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros.clear (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros.hasMarcos (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros._replace (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase.setVehicleHubCtx (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase.vehicleHubCtx (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase.initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase.currentVehicle (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter - **INHERITS** -> gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubPresenterBase (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__purchaseHeroTank (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__isHeroTank (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter.setVehicleHubCtx (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onLBStatusChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onWalletStatusChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__fillViewModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__fillResearchPurchase (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onShowBlueprint (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onRestoreChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onTradeInVehicleToSellSelected (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__promo (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onAction (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__setActionState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getAllPossibleVehiclesToSell (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.addTradeInPriceIfNeeded (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getAllPossibleVehiclesToBuy (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getSelectedVehicleToBuy (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.hasAvailableOffer (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getTradeInDiscounts (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getExpirationTime (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.selectVehicleToSell (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getSelectedVehicleToSell (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getTradeInPrice (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.validatePossibleVehicleToBuy (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getConfig (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getVehiclesToSell (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getPossibleVehiclesToBuy (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getVehiclesToBuy (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.selectVehicleToBuy (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getBlueprintFragments (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setActionState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setPromoTitle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setFreeXp (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getCurrency (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getNotInShopVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getBlueprintTotal (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getPromoTitle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getElite (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setPrice (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setOldPrice (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setPremium (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getCanTradeIn (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getCombatXp (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setCooldownTimeLeft (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setElite (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getPremium (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getPrice (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setPromoFinishTime (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getActionState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getTimeLeft (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setActionStateReason (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setCurrency (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setPriceDiscount (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setCombatXp (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getPriceDiscount (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setAction (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getOldPrice (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setBlueprintTotal (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getAction (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setTimeLeft (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getActionStateReason (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getFreeXp (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setBlueprintFragments (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getCooldownTimeLeft (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setCanTradeIn (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getPromoFinishTime (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setNotInShopVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController.status (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController.isSyncing (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.useStats (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.eventNames (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.setSetting (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getSetting (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.isActive (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBox (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.VehicleBuyEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.Currency - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.Currency - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.Currency - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ActualPrice - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getCurrentFromBoxes (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getCurrentRelatedURL (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getCurrentTankStyleId (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getRandomTankCD (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getCurrentShopUrl (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.setDebugTankCD (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.setEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getCurrentVehicleName (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getCurrentTankCrew (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.setInteractive (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getCurrentTankCD (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController.getDismissedTankmen (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController.getTankmenBeingDeleted (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController.getMaxTankmenBufferLength (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController - **DECLARES_METHOD** -> gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController.getTankmenDeletedBySelling (Runtime class dictionary)