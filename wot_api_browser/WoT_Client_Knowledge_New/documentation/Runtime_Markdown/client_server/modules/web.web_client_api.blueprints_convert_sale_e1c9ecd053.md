# web.web_client_api.blueprints_convert_sale

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.blueprints_convert_sale
- **Objects:** 147
- **Updated:** 2026-12-02 11:23:41

## Objects

### web.web_client_api.blueprints_convert_sale

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/blueprints_convert_sale/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "BigWorld", 
    "BlueprintsConvertSaleWebApi", 
    "Field", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "NATION_NAMES", 
    "ProcessExchangeBlueprintsProcessor", 
    "VehicleBlueprintBonus", 
    "W2CSchema", 
    "_BCS_ACTION_POSTFIX", 
    "_ExchangeBlueprintSchema", 
    "_GetOfferByCategorySchema", 
    "_MAX_VISIBLE_NATION_ICONS", 
    "absolute_import", 
    "basestring", 
    "decimal_round", 
    "dependency", 
    "getNonQuestBonuses", 
    "viewitems", 
    "w2c", 
    "w2capi", 
    "wrap"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.blueprints_convert_sale.BlueprintsConvertSaleWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_eventsCache", 
    "_itemsCache", 
    "_lobbyContext", 
    "doExchangeBlueprints", 
    "getBlueprintBalance", 
    "getBlueprintExchangeCategories", 
    "getBlueprintOfferByCategory", 
    "getExchangeEndTime", 
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.blueprints_convert_sale.BlueprintsConvertSaleWebApi.doExchangeBlueprints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.BlueprintsConvertSaleWebApi"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.blueprints_convert_sale.BlueprintsConvertSaleWebApi.getBlueprintBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.BlueprintsConvertSaleWebApi"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.blueprints_convert_sale.BlueprintsConvertSaleWebApi.getBlueprintExchangeCategories

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.BlueprintsConvertSaleWebApi"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.blueprints_convert_sale.BlueprintsConvertSaleWebApi.getBlueprintOfferByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.BlueprintsConvertSaleWebApi"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.blueprints_convert_sale.BlueprintsConvertSaleWebApi.getExchangeEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.BlueprintsConvertSaleWebApi"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.blueprints_convert_sale.BlueprintsConvertSaleWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.BlueprintsConvertSaleWebApi"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.Field

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.blueprints_convert_sale.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.Field"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.blueprints_convert_sale.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.Field"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.blueprints_convert_sale.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### web.web_client_api.blueprints_convert_sale.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### web.web_client_api.blueprints_convert_sale.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### web.web_client_api.blueprints_convert_sale.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### web.web_client_api.blueprints_convert_sale.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Missions and Objectives

### web.web_client_api.blueprints_convert_sale.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### web.web_client_api.blueprints_convert_sale.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### web.web_client_api.blueprints_convert_sale.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### web.web_client_api.blueprints_convert_sale.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### web.web_client_api.blueprints_convert_sale.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### web.web_client_api.blueprints_convert_sale.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Store and Purchases

### web.web_client_api.blueprints_convert_sale.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.blueprints_convert_sale.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### web.web_client_api.blueprints_convert_sale.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### web.web_client_api.blueprints_convert_sale.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### web.web_client_api.blueprints_convert_sale.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### web.web_client_api.blueprints_convert_sale.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### web.web_client_api.blueprints_convert_sale.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### web.web_client_api.blueprints_convert_sale.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Missions and Objectives

### web.web_client_api.blueprints_convert_sale.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### web.web_client_api.blueprints_convert_sale.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### web.web_client_api.blueprints_convert_sale.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### web.web_client_api.blueprints_convert_sale.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### web.web_client_api.blueprints_convert_sale.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.blueprints_convert_sale.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### web.web_client_api.blueprints_convert_sale.IItemsCache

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

**Additional Topics:** Equipment and Consumables

### web.web_client_api.blueprints_convert_sale.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.blueprints_convert_sale.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.blueprints_convert_sale.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.blueprints_convert_sale.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.blueprints_convert_sale.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.blueprints_convert_sale.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.blueprints_convert_sale.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.blueprints_convert_sale.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.blueprints_convert_sale.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.blueprints_convert_sale.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.blueprints_convert_sale.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### web.web_client_api.blueprints_convert_sale.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, XML and Game Configuration

### web.web_client_api.blueprints_convert_sale.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.ProcessExchangeBlueprintsProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### web.web_client_api.blueprints_convert_sale.ProcessExchangeBlueprintsProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.ProcessExchangeBlueprintsProcessor"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Platform and System Integration

### web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_HTML_TEMPLATE", 
    "_VehicleBlueprintBonus__getVehicleName", 
    "_format", 
    "_getDescription", 
    "_getFormattedMessage", 
    "_getFragmentCD", 
    "_getWrappedBonusList", 
    "_getWrapperType", 
    "_isFinalFragment", 
    "canPacked", 
    "formatBlueprintValue", 
    "formatUserNameValue", 
    "getBlueprintName", 
    "getBlueprintSpecialAlias", 
    "getBlueprintSpecialArgs", 
    "getBlueprintTooltipName", 
    "getCount", 
    "getIconResource", 
    "getImage", 
    "getImageCategory", 
    "getLabel", 
    "getTooltip", 
    "getWrappedLootBoxesBonusList"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus._VehicleBlueprintBonus__getVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleSubset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus._getFormattedMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleSubset, formattedValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus._getFragmentCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus._getWrapperType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus._isFinalFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus.canPacked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus.formatBlueprintValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus.formatUserNameValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus.getBlueprintName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus.getBlueprintSpecialAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus.getBlueprintSpecialArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus.getBlueprintTooltipName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus.getIconResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles

### web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus.getImage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus.getImageCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus.getWrappedLootBoxesBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.blueprints_convert_sale.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.blueprints_convert_sale._BCS_ACTION_POSTFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

_BCS

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.blueprints_convert_sale._ExchangeBlueprintSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "count", 
    "offerID"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.blueprints_convert_sale._GetOfferByCategorySchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "category"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### web.web_client_api.blueprints_convert_sale._MAX_VISIBLE_NATION_ICONS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.blueprints_convert_sale.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### web.web_client_api.blueprints_convert_sale.decimal_round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.blueprints_convert_sale.getNonQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### web.web_client_api.blueprints_convert_sale.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### web.web_client_api.blueprints_convert_sale.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.blueprints_convert_sale.w2capi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=, key=, finiHandlerName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### web.web_client_api.blueprints_convert_sale.wrap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- web.web_client_api.blueprints_convert_sale.BlueprintsConvertSaleWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.blueprints_convert_sale.BlueprintsConvertSaleWebApi - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.BlueprintsConvertSaleWebApi.getBlueprintExchangeCategories (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.BlueprintsConvertSaleWebApi - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.BlueprintsConvertSaleWebApi.doExchangeBlueprints (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.BlueprintsConvertSaleWebApi - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.BlueprintsConvertSaleWebApi.getExchangeEndTime (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.BlueprintsConvertSaleWebApi - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.BlueprintsConvertSaleWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.BlueprintsConvertSaleWebApi - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.BlueprintsConvertSaleWebApi.getBlueprintOfferByCategory (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.BlueprintsConvertSaleWebApi - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.BlueprintsConvertSaleWebApi.getBlueprintBalance (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale._ExchangeBlueprintSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.blueprints_convert_sale.ProcessExchangeBlueprintsProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- web.web_client_api.blueprints_convert_sale.ProcessExchangeBlueprintsProcessor - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ProcessExchangeBlueprintsProcessor._request (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus.formatUserNameValue (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus.canPacked (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus._VehicleBlueprintBonus__getVehicleName (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus.getImageCategory (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus._getWrapperType (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus.getIconResource (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus._isFinalFragment (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus.getLabel (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus.getCount (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus.getBlueprintName (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus._getFragmentCD (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus.getTooltip (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus._getFormattedMessage (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus._format (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus._getWrappedBonusList (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus._getDescription (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus.getBlueprintTooltipName (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus.formatBlueprintValue (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus.getBlueprintSpecialArgs (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus.getImage (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.VehicleBlueprintBonus.getBlueprintSpecialAlias (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.blueprints_convert_sale.Field - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.Field.hasType (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.Field - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.blueprints_convert_sale.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.blueprints_convert_sale.IItemsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.blueprints_convert_sale.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.blueprints_convert_sale.IItemsCache.items (Runtime property descriptor)
- web.web_client_api.blueprints_convert_sale.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.blueprints_convert_sale.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.web_client_api.blueprints_convert_sale.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IItemsCache.update (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IItemsCache.fini (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IItemsCache.init (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IItemsCache.onDisconnected (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.getCredentials (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.getRegionCode (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.getServerSettings (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_PROPERTY** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.isAccountComplete (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.getPeripheryName (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.setCredentials (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.update (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.setServerSettings (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.setAccountComplete (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.getBattlesCount (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.clear (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.getGuiCtx (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_PROPERTY** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.collectUiStats (Runtime property descriptor)
- web.web_client_api.blueprints_convert_sale.ILobbyContext - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.blueprints_convert_sale.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_PROPERTY** -> web.web_client_api.blueprints_convert_sale.IEventsCache.dailyQuests (Runtime property descriptor)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getGroups (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_PROPERTY** -> web.web_client_api.blueprints_convert_sale.IEventsCache.prefetcher (Runtime property descriptor)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.fini (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getActiveQuests (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getAllQuests (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_PROPERTY** -> web.web_client_api.blueprints_convert_sale.IEventsCache.questsProgress (Runtime property descriptor)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getCompensation (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getBattleQuests (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_PROPERTY** -> web.web_client_api.blueprints_convert_sale.IEventsCache.isStarted (Runtime property descriptor)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getCurrentEvents (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.start (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getQuests (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getPremiumQuests (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getMotiveQuests (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getDailyQuests (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_PROPERTY** -> web.web_client_api.blueprints_convert_sale.IEventsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.stop (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getActionEntities (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getRankedQuests (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.init (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getAllEvents (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.clear (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getHiddenQuests (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getQuestByID (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getAffectedAction (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getProgressiveReward (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getRentAction (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getEvents (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getEconomicsAction (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getActions (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.update (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getPersonalMissions (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getItemAction (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getBoosterAction (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.blueprints_convert_sale.IEventsCache.getFutureEvents (Runtime class dictionary)
- web.web_client_api.blueprints_convert_sale._GetOfferByCategorySchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.blueprints_convert_sale - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.blueprints_convert_sale - **IMPORTS** -> BigWorld (Runtime module namespace reference)