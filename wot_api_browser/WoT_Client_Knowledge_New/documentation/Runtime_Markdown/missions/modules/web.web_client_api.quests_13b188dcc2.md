# web.web_client_api.quests

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Missions and Objectives
- **Identifier:** REPL://module/web.web_client_api.quests
- **Objects:** 235
- **Updated:** 2026-12-02 11:23:42

## Objects

### web.web_client_api.quests

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/quests/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "CONDITION_SIZE", 
    "CardBattleConditionsFormatters", 
    "Field", 
    "HIDDEN_BONUSES", 
    "IEventsCache", 
    "IMarathonEventsController", 
    "Quest", 
    "QuestsWebApi", 
    "RES_ICONS", 
    "W2CSchema", 
    "_QuestsSchema", 
    "_RawQuestConditionsFormatters", 
    "_RequestQuestBonusSchema", 
    "_formatQuestBonuses", 
    "_formatQuestConditions", 
    "_logger", 
    "_questAsDict", 
    "absolute_import", 
    "basestring", 
    "dependency", 
    "i18n", 
    "itertools", 
    "logging", 
    "sanitizeResPath", 
    "sys", 
    "typing", 
    "viewitems", 
    "viewvalues", 
    "w2c", 
    "w2capi"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.AWARDS_SIZES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BIG", 
    "S232X174", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.CONDITION_SIZE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "MINIMIZED", 
    "NORMAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.CardBattleConditionsFormatters

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALT_DESCR_LINES", 
    "ICON_SIZE", 
    "MAX_CONDITIONS_IN_CARD", 
    "MAX_DESC_LINES", 
    "_getFormattedField", 
    "_packCondition", 
    "_packConditions", 
    "_packSeparator", 
    "format"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.MissionBonusAndPostBattleCondFormatter"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.CardBattleConditionsFormatters._getFormattedField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, field)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.CardBattleConditionsFormatters"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.CardBattleConditionsFormatters._packCondition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.CardBattleConditionsFormatters"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.CardBattleConditionsFormatters._packConditions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.CardBattleConditionsFormatters"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.CardBattleConditionsFormatters._packSeparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.CardBattleConditionsFormatters"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.CardBattleConditionsFormatters.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.CardBattleConditionsFormatters"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.Field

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Field"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Field"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.IEventsCache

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Client-Server Communication, Events and Handlers

### web.web_client_api.quests.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

### web.web_client_api.quests.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

### web.web_client_api.quests.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.quests.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.quests.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Progression and Economy

### web.web_client_api.quests.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.quests.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IMarathonEventsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "addMarathon", 
    "delMarathon", 
    "doesShowAnyMissionsTab", 
    "getFirstEnabledMarathon", 
    "getMarathon", 
    "getMarathons", 
    "getPrefix", 
    "getPrimaryMarathon", 
    "getQuestsData", 
    "getTokensData", 
    "getVisibleInPostBattleQuests", 
    "isAnyActive", 
    "onFlagUpdateNotify", 
    "onMarathonDataChanged", 
    "onVehicleReceived"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IMarathonEventsController.addMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IMarathonEventsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IMarathonEventsController.delMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IMarathonEventsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IMarathonEventsController.doesShowAnyMissionsTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IMarathonEventsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IMarathonEventsController.getFirstEnabledMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IMarathonEventsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IMarathonEventsController.getMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prefix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IMarathonEventsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IMarathonEventsController.getMarathons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IMarathonEventsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IMarathonEventsController.getPrefix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IMarathonEventsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IMarathonEventsController.getPrimaryMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IMarathonEventsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IMarathonEventsController.getQuestsData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IMarathonEventsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IMarathonEventsController.getTokensData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IMarathonEventsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IMarathonEventsController.getVisibleInPostBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IMarathonEventsController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.IMarathonEventsController.isAnyActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.IMarathonEventsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.Quest

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "_Quest__checkGroupedCompletion", 
    "_Quest__getVehicleStyleBonuses", 
    "_Quest__linkedActions", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_bonusDecorator", 
    "_checkConditions", 
    "_checkVehicleConditions", 
    "_children", 
    "_conditions", 
    "_data", 
    "_groupID", 
    "_id", 
    "_meta", 
    "_parents", 
    "_parentsName", 
    "_progress", 
    "accountReqs", 
    "bonusCond", 
    "eventsCache", 
    "getBonusCount", 
    "getBonuses", 
    "getChildren", 
    "getCompensation", 
    "getConditionsDescription", 
    "getGroupType", 
    "getParents", 
    "getParentsName", 
    "getProgressData", 
    "getProgressExpiryTime", 
    "getRawBonuses", 
    "getSuitableVehicles", 
    "getUserType", 
    "hasBonusType", 
    "hasPremIGRVehBonus", 
    "isAvailable", 
    "isCompensationPossible", 
    "isCompleted", 
    "isCompletedByGroup", 
    "itemsCache", 
    "linkedActions", 
    "lobbyContext", 
    "postBattleCond", 
    "postBattleInfo", 
    "preBattleCond", 
    "setChildren", 
    "setParents", 
    "setParentsName", 
    "shouldBeShown", 
    "showMissionAction", 
    "vehicleReqs"
  ], 
  "bases": [
    "gui.server_events.event_items.ServerEventAbstract"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.Quest._Quest__checkGroupedCompletion

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.Quest._Quest__getVehicleStyleBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehiclesData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Equipment and Consumables, Vehicles

### web.web_client_api.quests.Quest._bonusDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Python API and Object Model

### web.web_client_api.quests.Quest._checkConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.Quest._checkVehicleConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### web.web_client_api.quests.Quest.getBonusCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.Quest.getBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.Quest.getChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.Quest.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.Quest.getConditionsDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.Quest.getGroupType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.Quest.getParents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.Quest.getParentsName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.Quest.getProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.Quest.getProgressExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.Quest.getRawBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.Quest.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### web.web_client_api.quests.Quest.getUserType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.Quest.hasBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.Quest.hasPremIGRVehBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.Quest.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.Quest.isCompensationPossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.Quest.isCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.Quest.isCompletedByGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupByKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.Quest.linkedActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.Quest.postBattleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.Quest.setChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, children)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.Quest.setParents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parents)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.Quest.setParentsName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parentsName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.Quest.shouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.Quest.showMissionAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.Quest"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.QuestsWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "_eventsCache", 
    "_marathonsCtrl", 
    "getHandlers", 
    "handleGetQuests", 
    "handleGetQuestsOld", 
    "handleGetStep", 
    "handleGetTokens", 
    "requestQuestDescr", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.QuestsWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.QuestsWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.QuestsWebApi.handleGetQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.QuestsWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.QuestsWebApi.handleGetQuestsOld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.QuestsWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.QuestsWebApi.handleGetStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.QuestsWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.QuestsWebApi.handleGetTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.QuestsWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.QuestsWebApi.requestQuestDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.QuestsWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Client-Server Communication, File System and Packages

### web.web_client_api.quests.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Client-Server Communication, File System and Packages

### web.web_client_api.quests.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Client-Server Communication, File System and Packages

### web.web_client_api.quests.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables, Client-Server Communication, File System and Packages

### web.web_client_api.quests.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### web.web_client_api.quests.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### web.web_client_api.quests.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### web.web_client_api.quests.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### web.web_client_api.quests.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Progression and Economy

### web.web_client_api.quests.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### web.web_client_api.quests.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.quests.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### web.web_client_api.quests.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### web.web_client_api.quests.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### web.web_client_api.quests.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### web.web_client_api.quests.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, File System and Packages

### web.web_client_api.quests.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

### web.web_client_api.quests.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

### web.web_client_api.quests.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

### web.web_client_api.quests.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

### web.web_client_api.quests.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

### web.web_client_api.quests.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

### web.web_client_api.quests.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

### web.web_client_api.quests.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

### web.web_client_api.quests.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

### web.web_client_api.quests.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Store and Purchases

### web.web_client_api.quests.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Store and Purchases

### web.web_client_api.quests.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### web.web_client_api.quests.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration

### web.web_client_api.quests.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### web.web_client_api.quests.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### web.web_client_api.quests.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### web.web_client_api.quests.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, File System and Packages, User Interface

### web.web_client_api.quests.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Store and Purchases

### web.web_client_api.quests.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### web.web_client_api.quests.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### web.web_client_api.quests.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### web.web_client_api.quests.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### web.web_client_api.quests.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### web.web_client_api.quests.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests.RES_ICONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### web.web_client_api.quests.W2CSchema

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests._QuestsSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "ids"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests._RawQuestConditionsFormatters

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ICON_SIZE", 
    "MAX_CONDITIONS_IN_CARD", 
    "_getFormattedField"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardBattleConditionsFormatters"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests._RawQuestConditionsFormatters._getFormattedField

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, field)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.quests._RawQuestConditionsFormatters"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests._RequestQuestBonusSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "quest_id_base"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests._formatQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests._formatQuestConditions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests._logger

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Logging and Diagnostics

### web.web_client_api.quests._questAsDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.basestring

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text

### web.web_client_api.quests.sanitizeResPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (relPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, File System and Packages

### web.web_client_api.quests.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### web.web_client_api.quests.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### web.web_client_api.quests.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.quests.w2capi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=, key=, finiHandlerName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

## Relationships

- web.web_client_api.quests.AWARDS_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.quests.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.quests._QuestsSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.quests - **IMPORTS** -> sys (Runtime module namespace reference)
- web.web_client_api.quests.IMarathonEventsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.quests.IMarathonEventsController - **DECLARES_METHOD** -> web.web_client_api.quests.IMarathonEventsController.getMarathons (Runtime class dictionary)
- web.web_client_api.quests.IMarathonEventsController - **DECLARES_METHOD** -> web.web_client_api.quests.IMarathonEventsController.addMarathon (Runtime class dictionary)
- web.web_client_api.quests.IMarathonEventsController - **DECLARES_METHOD** -> web.web_client_api.quests.IMarathonEventsController.getTokensData (Runtime class dictionary)
- web.web_client_api.quests.IMarathonEventsController - **DECLARES_METHOD** -> web.web_client_api.quests.IMarathonEventsController.isAnyActive (Runtime class dictionary)
- web.web_client_api.quests.IMarathonEventsController - **DECLARES_METHOD** -> web.web_client_api.quests.IMarathonEventsController.getFirstEnabledMarathon (Runtime class dictionary)
- web.web_client_api.quests.IMarathonEventsController - **DECLARES_METHOD** -> web.web_client_api.quests.IMarathonEventsController.doesShowAnyMissionsTab (Runtime class dictionary)
- web.web_client_api.quests.IMarathonEventsController - **DECLARES_METHOD** -> web.web_client_api.quests.IMarathonEventsController.getMarathon (Runtime class dictionary)
- web.web_client_api.quests.IMarathonEventsController - **DECLARES_METHOD** -> web.web_client_api.quests.IMarathonEventsController.delMarathon (Runtime class dictionary)
- web.web_client_api.quests.IMarathonEventsController - **DECLARES_METHOD** -> web.web_client_api.quests.IMarathonEventsController.getPrefix (Runtime class dictionary)
- web.web_client_api.quests.IMarathonEventsController - **DECLARES_METHOD** -> web.web_client_api.quests.IMarathonEventsController.getPrimaryMarathon (Runtime class dictionary)
- web.web_client_api.quests.IMarathonEventsController - **DECLARES_METHOD** -> web.web_client_api.quests.IMarathonEventsController.getVisibleInPostBattleQuests (Runtime class dictionary)
- web.web_client_api.quests.IMarathonEventsController - **DECLARES_METHOD** -> web.web_client_api.quests.IMarathonEventsController.getQuestsData (Runtime class dictionary)
- web.web_client_api.quests - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- web.web_client_api.quests - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- web.web_client_api.quests.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.boosterIconPath (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getResource (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getFilterNation (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getTokenImage (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getMapPath (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getSeasonImage (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getLevelIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getFilterLevel (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getNationFlag (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getBonusIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- web.web_client_api.quests.RES_ICONS - **DECLARES_METHOD** -> web.web_client_api.quests.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- web.web_client_api.quests.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.quests.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.quests.Field - **DECLARES_METHOD** -> web.web_client_api.quests.Field.hasType (Runtime class dictionary)
- web.web_client_api.quests.Field - **DECLARES_METHOD** -> web.web_client_api.quests.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.quests - **IMPORTS** -> logging (Runtime module namespace reference)
- web.web_client_api.quests.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.quests.IEventsCache - **DECLARES_PROPERTY** -> web.web_client_api.quests.IEventsCache.dailyQuests (Runtime property descriptor)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getGroups (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_PROPERTY** -> web.web_client_api.quests.IEventsCache.prefetcher (Runtime property descriptor)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.fini (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getActiveQuests (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getAllQuests (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_PROPERTY** -> web.web_client_api.quests.IEventsCache.questsProgress (Runtime property descriptor)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getCompensation (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getBattleQuests (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_PROPERTY** -> web.web_client_api.quests.IEventsCache.isStarted (Runtime property descriptor)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getCurrentEvents (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.start (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getQuests (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getPremiumQuests (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getMotiveQuests (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getDailyQuests (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_PROPERTY** -> web.web_client_api.quests.IEventsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.stop (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getActionEntities (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getRankedQuests (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.init (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getAllEvents (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.clear (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getHiddenQuests (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getQuestByID (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getAffectedAction (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getProgressiveReward (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getRentAction (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getEvents (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getEconomicsAction (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getActions (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.update (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getPersonalMissions (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getItemAction (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getBoosterAction (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- web.web_client_api.quests.IEventsCache - **DECLARES_METHOD** -> web.web_client_api.quests.IEventsCache.getFutureEvents (Runtime class dictionary)
- web.web_client_api.quests.CONDITION_SIZE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.quests._RequestQuestBonusSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.quests.CardBattleConditionsFormatters - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.MissionBonusAndPostBattleCondFormatter (Runtime class __bases__)
- web.web_client_api.quests.CardBattleConditionsFormatters - **DECLARES_METHOD** -> web.web_client_api.quests.CardBattleConditionsFormatters._packConditions (Runtime class dictionary)
- web.web_client_api.quests.CardBattleConditionsFormatters - **DECLARES_METHOD** -> web.web_client_api.quests.CardBattleConditionsFormatters.format (Runtime class dictionary)
- web.web_client_api.quests.CardBattleConditionsFormatters - **DECLARES_METHOD** -> web.web_client_api.quests.CardBattleConditionsFormatters._packCondition (Runtime class dictionary)
- web.web_client_api.quests.CardBattleConditionsFormatters - **DECLARES_METHOD** -> web.web_client_api.quests.CardBattleConditionsFormatters._packSeparator (Runtime class dictionary)
- web.web_client_api.quests.CardBattleConditionsFormatters - **DECLARES_METHOD** -> web.web_client_api.quests.CardBattleConditionsFormatters._getFormattedField (Runtime class dictionary)
- web.web_client_api.quests - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.quests - **IMPORTS** -> itertools (Runtime module namespace reference)
- web.web_client_api.quests.Quest - **INHERITS** -> gui.server_events.event_items.ServerEventAbstract (Runtime class __bases__)
- web.web_client_api.quests.Quest - **DECLARES_METHOD** -> web.web_client_api.quests.Quest.isCompleted (Runtime class dictionary)
- web.web_client_api.quests.Quest - **DECLARES_METHOD** -> web.web_client_api.quests.Quest.isCompletedByGroup (Runtime class dictionary)
- web.web_client_api.quests.Quest - **DECLARES_METHOD** -> web.web_client_api.quests.Quest.getCompensation (Runtime class dictionary)
- web.web_client_api.quests.Quest - **DECLARES_METHOD** -> web.web_client_api.quests.Quest.setParentsName (Runtime class dictionary)
- web.web_client_api.quests.Quest - **DECLARES_METHOD** -> web.web_client_api.quests.Quest._Quest__checkGroupedCompletion (Runtime class dictionary)
- web.web_client_api.quests.Quest - **DECLARES_METHOD** -> web.web_client_api.quests.Quest.getParentsName (Runtime class dictionary)
- web.web_client_api.quests.Quest - **DECLARES_METHOD** -> web.web_client_api.quests.Quest.getProgressExpiryTime (Runtime class dictionary)
- web.web_client_api.quests.Quest - **DECLARES_METHOD** -> web.web_client_api.quests.Quest.getChildren (Runtime class dictionary)
- web.web_client_api.quests.Quest - **DECLARES_METHOD** -> web.web_client_api.quests.Quest.setParents (Runtime class dictionary)
- web.web_client_api.quests.Quest - **DECLARES_METHOD** -> web.web_client_api.quests.Quest.postBattleInfo (Runtime class dictionary)
- web.web_client_api.quests.Quest - **DECLARES_PROPERTY** -> web.web_client_api.quests.Quest.linkedActions (Runtime property descriptor)
- web.web_client_api.quests.Quest - **DECLARES_METHOD** -> web.web_client_api.quests.Quest._bonusDecorator (Runtime class dictionary)
- web.web_client_api.quests.Quest - **DECLARES_METHOD** -> web.web_client_api.quests.Quest.shouldBeShown (Runtime class dictionary)
- web.web_client_api.quests.Quest - **DECLARES_METHOD** -> web.web_client_api.quests.Quest.hasPremIGRVehBonus (Runtime class dictionary)
- web.web_client_api.quests.Quest - **DECLARES_METHOD** -> web.web_client_api.quests.Quest.getSuitableVehicles (Runtime class dictionary)
- web.web_client_api.quests.Quest - **DECLARES_METHOD** -> web.web_client_api.quests.Quest.isCompensationPossible (Runtime class dictionary)
- web.web_client_api.quests.Quest - **DECLARES_METHOD** -> web.web_client_api.quests.Quest._checkVehicleConditions (Runtime class dictionary)
- web.web_client_api.quests.Quest - **DECLARES_METHOD** -> web.web_client_api.quests.Quest._checkConditions (Runtime class dictionary)
- web.web_client_api.quests.Quest - **DECLARES_METHOD** -> web.web_client_api.quests.Quest.getParents (Runtime class dictionary)
- web.web_client_api.quests.Quest - **DECLARES_METHOD** -> web.web_client_api.quests.Quest.getGroupType (Runtime class dictionary)
- web.web_client_api.quests.Quest - **DECLARES_METHOD** -> web.web_client_api.quests.Quest.getProgressData (Runtime class dictionary)
- web.web_client_api.quests.Quest - **DECLARES_METHOD** -> web.web_client_api.quests.Quest.getBonuses (Runtime class dictionary)
- web.web_client_api.quests.Quest - **DECLARES_METHOD** -> web.web_client_api.quests.Quest.showMissionAction (Runtime class dictionary)
- web.web_client_api.quests.Quest - **DECLARES_METHOD** -> web.web_client_api.quests.Quest.hasBonusType (Runtime class dictionary)
- web.web_client_api.quests.Quest - **DECLARES_METHOD** -> web.web_client_api.quests.Quest.getBonusCount (Runtime class dictionary)
- web.web_client_api.quests.Quest - **DECLARES_METHOD** -> web.web_client_api.quests.Quest.getUserType (Runtime class dictionary)
- web.web_client_api.quests.Quest - **DECLARES_METHOD** -> web.web_client_api.quests.Quest.getConditionsDescription (Runtime class dictionary)
- web.web_client_api.quests.Quest - **DECLARES_METHOD** -> web.web_client_api.quests.Quest._Quest__getVehicleStyleBonuses (Runtime class dictionary)
- web.web_client_api.quests.Quest - **DECLARES_METHOD** -> web.web_client_api.quests.Quest.setChildren (Runtime class dictionary)
- web.web_client_api.quests.Quest - **DECLARES_METHOD** -> web.web_client_api.quests.Quest.isAvailable (Runtime class dictionary)
- web.web_client_api.quests.Quest - **DECLARES_METHOD** -> web.web_client_api.quests.Quest.getRawBonuses (Runtime class dictionary)
- web.web_client_api.quests._RawQuestConditionsFormatters - **INHERITS** -> gui.Scaleform.daapi.view.lobby.missions.cards_formatters.CardBattleConditionsFormatters (Runtime class __bases__)
- web.web_client_api.quests._RawQuestConditionsFormatters - **DECLARES_METHOD** -> web.web_client_api.quests._RawQuestConditionsFormatters._getFormattedField (Runtime class dictionary)
- web.web_client_api.quests - **IMPORTS** -> typing (Runtime module namespace reference)
- web.web_client_api.quests.QuestsWebApi - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.quests.QuestsWebApi - **DECLARES_METHOD** -> web.web_client_api.quests.QuestsWebApi.handleGetQuests (Runtime class dictionary)
- web.web_client_api.quests.QuestsWebApi - **DECLARES_METHOD** -> web.web_client_api.quests.QuestsWebApi.requestQuestDescr (Runtime class dictionary)
- web.web_client_api.quests.QuestsWebApi - **DECLARES_METHOD** -> web.web_client_api.quests.QuestsWebApi.handleGetQuestsOld (Runtime class dictionary)
- web.web_client_api.quests.QuestsWebApi - **DECLARES_METHOD** -> web.web_client_api.quests.QuestsWebApi.handleGetTokens (Runtime class dictionary)
- web.web_client_api.quests.QuestsWebApi - **DECLARES_METHOD** -> web.web_client_api.quests.QuestsWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.quests.QuestsWebApi - **DECLARES_METHOD** -> web.web_client_api.quests.QuestsWebApi.handleGetStep (Runtime class dictionary)