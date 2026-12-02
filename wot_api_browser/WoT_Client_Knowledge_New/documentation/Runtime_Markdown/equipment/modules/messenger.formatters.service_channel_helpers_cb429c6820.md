# messenger.formatters.service_channel_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.formatters.service_channel_helpers
- **Objects:** 108
- **Updated:** 2026-12-02 11:21:46

## Objects

### messenger.formatters.service_channel_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/formatters/service_channel_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "BONUS_MERGERS", 
    "BattleTokensBonus", 
    "COLLECTION_ITEM_PREFIX_NAME", 
    "CustomizationNamesToTypes", 
    "DB_ID_TO_RECORD", 
    "DEFAULT_MESSAGE", 
    "EOL", 
    "IEventsCache", 
    "IItemsCache", 
    "MessageData", 
    "PM_BRANCH", 
    "TYPE_CHECKING", 
    "_CustomizationItemData", 
    "_logger", 
    "_mergeSelectableCrewbook", 
    "absolute_import", 
    "chain", 
    "dependency", 
    "extractLockedStyle", 
    "g_settings", 
    "getCustomizationItem", 
    "getCustomizationItemData", 
    "getDefaultMessage", 
    "getPMAdvancedOperationAndQuest", 
    "getPotapovQuestPopUps", 
    "getRewardsForBoxes", 
    "getRewardsForQuests", 
    "logging", 
    "makeIntCompactDescrByID", 
    "mergeRewards", 
    "namedtuple", 
    "parseTokenBonusCount", 
    "popCollectionEntitlements", 
    "viewitems"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.service_channel_helpers.BattleTokensBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getUserName", 
    "eventsCache", 
    "formatValue", 
    "getWrappedEpicBonusList", 
    "getWrappedLootBoxesBonusList", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.formatters.service_channel_helpers.BattleTokensBonus._getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.BattleTokensBonus"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.formatters.service_channel_helpers.BattleTokensBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.BattleTokensBonus"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.formatters.service_channel_helpers.BattleTokensBonus.getWrappedEpicBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.BattleTokensBonus"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.formatters.service_channel_helpers.BattleTokensBonus.getWrappedLootBoxesBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.BattleTokensBonus"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.formatters.service_channel_helpers.BattleTokensBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.BattleTokensBonus"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.formatters.service_channel_helpers.COLLECTION_ITEM_PREFIX_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

cllc_item

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.service_channel_helpers.DEFAULT_MESSAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

defaultMessage

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.service_channel_helpers.EOL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**




**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache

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

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Battle Logic, Events and Handlers, Missions and Objectives, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication, Store and Purchases

### messenger.formatters.service_channel_helpers.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, Missions and Objectives, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Progression and Economy, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.service_channel_helpers.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Social Features and Communication

### messenger.formatters.service_channel_helpers.IItemsCache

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

**Additional Topics:** Social Features and Communication

### messenger.formatters.service_channel_helpers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.service_channel_helpers.IItemsCache"
}

**Additional Topics:** Social Features and Communication, Vehicles

### messenger.formatters.service_channel_helpers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IItemsCache"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.service_channel_helpers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IItemsCache"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.service_channel_helpers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.service_channel_helpers.IItemsCache"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.service_channel_helpers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IItemsCache"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.service_channel_helpers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.IItemsCache"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.service_channel_helpers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.service_channel_helpers.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.formatters.service_channel_helpers.MessageData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

MessageData(data, settings)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.service_channel_helpers.MessageData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.MessageData"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.service_channel_helpers.MessageData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MessageData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.MessageData"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.service_channel_helpers.MessageData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MessageData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.MessageData"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.service_channel_helpers.MessageData.data

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.service_channel_helpers.MessageData"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.service_channel_helpers.MessageData.settings

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.service_channel_helpers.MessageData"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.service_channel_helpers.PM_BRANCH

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_BRANCH"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.service_channel_helpers.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.service_channel_helpers._CustomizationItemData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_CustomizationItemData(guiItemType, userName)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "guiItemType", 
    "userName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Social Features and Communication

### messenger.formatters.service_channel_helpers._CustomizationItemData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers._CustomizationItemData"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Social Features and Communication

### messenger.formatters.service_channel_helpers._CustomizationItemData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _CustomizationItemData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers._CustomizationItemData"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Social Features and Communication

### messenger.formatters.service_channel_helpers._CustomizationItemData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _CustomizationItemData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers._CustomizationItemData"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Social Features and Communication

### messenger.formatters.service_channel_helpers._CustomizationItemData.guiItemType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.service_channel_helpers._CustomizationItemData"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Social Features and Communication

### messenger.formatters.service_channel_helpers._CustomizationItemData.userName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.service_channel_helpers._CustomizationItemData"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Social Features and Communication

### messenger.formatters.service_channel_helpers._logger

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

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.formatters.service_channel_helpers._mergeSelectableCrewbook

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resultRewards, bonusName, bonusValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Social Features and Communication

### messenger.formatters.service_channel_helpers.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.service_channel_helpers.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.chain"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.service_channel_helpers.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.service_channel_helpers.chain"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.service_channel_helpers.extractLockedStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Social Features and Communication

### messenger.formatters.service_channel_helpers.getCustomizationItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemId, customizationName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Social Features and Communication

### messenger.formatters.service_channel_helpers.getCustomizationItemData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemId, customizationName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Social Features and Communication

### messenger.formatters.service_channel_helpers.getDefaultMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (normal=, bold=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.service_channel_helpers.getPMAdvancedOperationAndQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### messenger.formatters.service_channel_helpers.getPotapovQuestPopUps

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (message, isQuestOfThisGroup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### messenger.formatters.service_channel_helpers.getRewardsForBoxes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (message, boxIDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### messenger.formatters.service_channel_helpers.getRewardsForQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (message, questIDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### messenger.formatters.service_channel_helpers.makeIntCompactDescrByID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemTypeName, nationID, itemID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.service_channel_helpers.mergeRewards

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resultRewards, rewards)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### messenger.formatters.service_channel_helpers.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.service_channel_helpers.parseTokenBonusCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus, tokenName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.service_channel_helpers.popCollectionEntitlements

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.service_channel_helpers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- messenger.formatters.service_channel_helpers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- messenger.formatters.service_channel_helpers.PM_BRANCH - **INHERITS** -> potapov_quests.PQ_BRANCH (Runtime class __bases__)
- messenger.formatters.service_channel_helpers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- messenger.formatters.service_channel_helpers.IItemsCache - **DECLARES_PROPERTY** -> messenger.formatters.service_channel_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- messenger.formatters.service_channel_helpers.IItemsCache - **DECLARES_PROPERTY** -> messenger.formatters.service_channel_helpers.IItemsCache.items (Runtime property descriptor)
- messenger.formatters.service_channel_helpers.IItemsCache - **DECLARES_PROPERTY** -> messenger.formatters.service_channel_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- messenger.formatters.service_channel_helpers.IItemsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IItemsCache.update (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IItemsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IItemsCache.fini (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IItemsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IItemsCache.init (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IItemsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- messenger.formatters.service_channel_helpers._CustomizationItemData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger.formatters.service_channel_helpers._CustomizationItemData - **DECLARES_PROPERTY** -> messenger.formatters.service_channel_helpers._CustomizationItemData.userName (Runtime property descriptor)
- messenger.formatters.service_channel_helpers._CustomizationItemData - **DECLARES_PROPERTY** -> messenger.formatters.service_channel_helpers._CustomizationItemData.guiItemType (Runtime property descriptor)
- messenger.formatters.service_channel_helpers._CustomizationItemData - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers._CustomizationItemData._make (Runtime class dictionary)
- messenger.formatters.service_channel_helpers._CustomizationItemData - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers._CustomizationItemData._replace (Runtime class dictionary)
- messenger.formatters.service_channel_helpers._CustomizationItemData - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers._CustomizationItemData._asdict (Runtime class dictionary)
- messenger.formatters.service_channel_helpers - **IMPORTS** -> logging (Runtime module namespace reference)
- messenger.formatters.service_channel_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- messenger.formatters.service_channel_helpers.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_PROPERTY** -> messenger.formatters.service_channel_helpers.IEventsCache.dailyQuests (Runtime property descriptor)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getGroups (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_PROPERTY** -> messenger.formatters.service_channel_helpers.IEventsCache.prefetcher (Runtime property descriptor)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.fini (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getActiveQuests (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getAllQuests (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_PROPERTY** -> messenger.formatters.service_channel_helpers.IEventsCache.questsProgress (Runtime property descriptor)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getCompensation (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getBattleQuests (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_PROPERTY** -> messenger.formatters.service_channel_helpers.IEventsCache.isStarted (Runtime property descriptor)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getCurrentEvents (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.start (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getQuests (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getPremiumQuests (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getMotiveQuests (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getDailyQuests (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_PROPERTY** -> messenger.formatters.service_channel_helpers.IEventsCache.waitForSync (Runtime property descriptor)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.stop (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getActionEntities (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getRankedQuests (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.init (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getAllEvents (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.clear (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getHiddenQuests (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getQuestByID (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getAffectedAction (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getProgressiveReward (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getRentAction (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getEvents (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getEconomicsAction (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getActions (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.update (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getPersonalMissions (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getItemAction (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getBoosterAction (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.IEventsCache.getFutureEvents (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.BattleTokensBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- messenger.formatters.service_channel_helpers.BattleTokensBonus - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.BattleTokensBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.BattleTokensBonus - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.BattleTokensBonus.getWrappedEpicBonusList (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.BattleTokensBonus - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.BattleTokensBonus.formatValue (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.BattleTokensBonus - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.BattleTokensBonus.isShowInGUI (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.BattleTokensBonus - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.BattleTokensBonus._getUserName (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.service_channel_helpers.chain - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.chain.from_iterable (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.chain - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.chain.next (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.MessageData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger.formatters.service_channel_helpers.MessageData - **DECLARES_PROPERTY** -> messenger.formatters.service_channel_helpers.MessageData.settings (Runtime property descriptor)
- messenger.formatters.service_channel_helpers.MessageData - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.MessageData._make (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.MessageData - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.MessageData._replace (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.MessageData - **DECLARES_METHOD** -> messenger.formatters.service_channel_helpers.MessageData._asdict (Runtime class dictionary)
- messenger.formatters.service_channel_helpers.MessageData - **DECLARES_PROPERTY** -> messenger.formatters.service_channel_helpers.MessageData.data (Runtime property descriptor)