# last_stand.gui.game_control.ls_shop_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/last_stand.gui.game_control.ls_shop_controller
- **Objects:** 143
- **Updated:** 2026-12-02 11:20:35

## Objects

### last_stand.gui.game_control.ls_shop_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/game_control/ls_shop_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "Bundle", 
    "BuyBundleProcessor", 
    "Event", 
    "IEventsCache", 
    "ILSController", 
    "ILSShopController", 
    "LSShopController", 
    "Price", 
    "ProgressPointsSettings", 
    "ShopSettings", 
    "SystemMessages", 
    "TokensBonus", 
    "absolute_import", 
    "adisp_async", 
    "cmp", 
    "cmp_to_key", 
    "decorators", 
    "dependency", 
    "g_clientUpdateManager", 
    "getNonQuestBonuses", 
    "namedtuple", 
    "viewitems", 
    "viewkeys", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.Bundle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getCtx"
  ], 
  "bases": [
    "last_stand.gui.game_control.ls_shop_controller.Bundle"
  ]
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_shop_controller.Bundle.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.Bundle"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "MSG_KEY", 
    "_BuyBundleProcessor__pushSuccessMessage", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Platform and System Integration

### last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor.MSG_KEY

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor"
}

**Additional Topics:** Store and Purchases, XML and Game Configuration, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor._BuyBundleProcessor__pushSuccessMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Platform and System Integration

### last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor"
}

**Additional Topics:** Store and Purchases, Client-Server Communication, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_shop_controller.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.game_control.ls_shop_controller.ILSController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.game_control.ls_shop_controller.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### last_stand.gui.game_control.ls_shop_controller.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### last_stand.gui.game_control.ls_shop_controller.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### last_stand.gui.game_control.ls_shop_controller.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.ILSShopController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "checkIsEnoughBundles", 
    "getBundleByID", 
    "getProgressPointsInBundle", 
    "getPurchaseCount", 
    "isEnabled", 
    "keyBundles", 
    "onBundlesUpdated", 
    "onShopSettingsUpdated", 
    "purchaseBundle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.ILSShopController.checkIsEnoughBundles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_shop_controller.ILSShopController.getBundleByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_shop_controller.ILSShopController.getProgressPointsInBundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_shop_controller.ILSShopController.getPurchaseCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_shop_controller.ILSShopController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSShopController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.ILSShopController.keyBundles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_shop_controller.ILSShopController.purchaseBundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, int)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.ILSShopController"
}

**Additional Topics:** Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.LSShopController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_LSShopController__handleTokensUpdate", 
    "_LSShopController__updateSettings", 
    "_getBonuses", 
    "_getBundleDescrGroupKey", 
    "_getBundleGroupID", 
    "_getBundleLimit", 
    "_getBundleOrderInGroup", 
    "_getBundleUrl", 
    "_getBundles", 
    "_getConfig", 
    "_getPrice", 
    "_initBundles", 
    "_isWebShopBundle", 
    "checkIsEnoughBundles", 
    "eventsCache", 
    "fini", 
    "getBundleByID", 
    "getProgressPointsInBundle", 
    "getPurchaseCount", 
    "init", 
    "isEnabled", 
    "keyBundles", 
    "lsCtrl", 
    "onLobbyStarted", 
    "purchaseBundle"
  ], 
  "bases": [
    "last_stand.skeletons.ls_shop_controller.ILSShopController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.LSShopController._LSShopController__handleTokensUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.LSShopController._LSShopController__updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.LSShopController._getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.LSShopController._getBundleDescrGroupKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_shop_controller.LSShopController._getBundleGroupID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_shop_controller.LSShopController._getBundleLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_shop_controller.LSShopController._getBundleOrderInGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_shop_controller.LSShopController._getBundleUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_shop_controller.LSShopController._getBundles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_shop_controller.LSShopController._getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.LSShopController._getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, priceKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.LSShopController._initBundles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_shop_controller.LSShopController._isWebShopBundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_shop_controller.LSShopController.checkIsEnoughBundles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_shop_controller.LSShopController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.LSShopController.getBundleByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_shop_controller.LSShopController.getProgressPointsInBundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_shop_controller.LSShopController.getPurchaseCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_shop_controller.LSShopController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.LSShopController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.LSShopController.keyBundles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### last_stand.gui.game_control.ls_shop_controller.LSShopController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.LSShopController.purchaseBundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.LSShopController"
}

**Additional Topics:** Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.Price

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Price(currency, amount)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "amount", 
    "currency"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.Price._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.Price"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.Price._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Price object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.Price"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.Price._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Price object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.Price"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.Price.amount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.Price"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.Price.currency

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.Price"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.ProgressPointsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BONUS_NAME", 
    "NOTIFY_TOKEN", 
    "TOKEN", 
    "TOKEN_LIMIT", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.ShopSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "PURCHASED_SUFFIX", 
    "SHOP_BUNDLE_PREFFIX", 
    "TOKEN_TTL", 
    "WG_MONEY_CALLBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.TokensBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "TOKENS", 
    "_TOKEN_RECORD", 
    "formatValue", 
    "getCount", 
    "getTokens", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.TokensBonus._TOKEN_RECORD

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

_TOKEN_RECORD(id, expires, count, limit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.TokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.TokensBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.TokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.TokensBonus.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.TokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.TokensBonus.getTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.TokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.TokensBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.game_control.ls_shop_controller.TokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.cmp

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.cmp_to_key

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mycmp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.getNonQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.viewkeys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

### last_stand.gui.game_control.ls_shop_controller.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Store and Purchases

## Relationships

- last_stand.gui.game_control.ls_shop_controller.TokensBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- last_stand.gui.game_control.ls_shop_controller.TokensBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.TokensBonus.getTokens (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.TokensBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.TokensBonus.getCount (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.TokensBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.TokensBonus.formatValue (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.TokensBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.TokensBonus.isShowInGUI (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.TokensBonus - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.TokensBonus._TOKEN_RECORD (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_shop_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_shop_controller.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.game_control.ls_shop_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- last_stand.gui.game_control.ls_shop_controller.LSShopController - **INHERITS** -> last_stand.skeletons.ls_shop_controller.ILSShopController (Runtime class __bases__)
- last_stand.gui.game_control.ls_shop_controller.LSShopController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.LSShopController._LSShopController__updateSettings (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.LSShopController._getConfig (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.LSShopController._getBundleUrl (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.LSShopController._getBundleGroupID (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.LSShopController._isWebShopBundle (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.LSShopController._getBundleOrderInGroup (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.LSShopController.getPurchaseCount (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.LSShopController.checkIsEnoughBundles (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.LSShopController.keyBundles (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.LSShopController._getBundles (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.LSShopController.getProgressPointsInBundle (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.LSShopController.fini (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.LSShopController._initBundles (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.LSShopController.purchaseBundle (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.LSShopController.getBundleByID (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.LSShopController.onLobbyStarted (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.LSShopController._getBundleDescrGroupKey (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.LSShopController._getBonuses (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.LSShopController._getPrice (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.LSShopController.init (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.LSShopController._LSShopController__handleTokensUpdate (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.LSShopController._getBundleLimit (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.LSShopController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.LSShopController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor._successHandler (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor._request (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor._errorHandler (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor._BuyBundleProcessor__pushSuccessMessage (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.BuyBundleProcessor.MSG_KEY (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ProgressPointsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getGroups (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.prefetcher (Runtime property descriptor)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.fini (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.questsProgress (Runtime property descriptor)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getCompensation (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.isStarted (Runtime property descriptor)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.start (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.stop (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.init (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.clear (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getRentAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getActions (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.update (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getItemAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.IEventsCache - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.Price - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- last_stand.gui.game_control.ls_shop_controller.Price - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.Price._replace (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.Price - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.Price._make (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.Price - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_shop_controller.Price.currency (Runtime property descriptor)
- last_stand.gui.game_control.ls_shop_controller.Price - **DECLARES_PROPERTY** -> last_stand.gui.game_control.ls_shop_controller.Price.amount (Runtime property descriptor)
- last_stand.gui.game_control.ls_shop_controller.Price - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.Price._asdict (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.Bundle - **INHERITS** -> last_stand.gui.game_control.ls_shop_controller.Bundle (Runtime class __bases__)
- last_stand.gui.game_control.ls_shop_controller.Bundle - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.Bundle.getCtx (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.game_control.ls_shop_controller.ShopSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_shop_controller - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- last_stand.gui.game_control.ls_shop_controller.ILSShopController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_shop_controller.ILSShopController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.ILSShopController.getProgressPointsInBundle (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSShopController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.ILSShopController.purchaseBundle (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSShopController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.ILSShopController.getBundleByID (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSShopController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.ILSShopController.isEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSShopController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.ILSShopController.getPurchaseCount (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSShopController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.ILSShopController.checkIsEnoughBundles (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller.ILSShopController - **DECLARES_METHOD** -> last_stand.gui.game_control.ls_shop_controller.ILSShopController.keyBundles (Runtime class dictionary)
- last_stand.gui.game_control.ls_shop_controller - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- last_stand.gui.game_control.ls_shop_controller - **IMPORTS** -> Event (Runtime module namespace reference)