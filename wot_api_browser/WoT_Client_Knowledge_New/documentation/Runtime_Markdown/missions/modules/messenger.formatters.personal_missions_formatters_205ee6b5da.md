# messenger.formatters.personal_missions_formatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Missions and Objectives
- **Identifier:** REPL://module/messenger.formatters.personal_missions_formatters
- **Objects:** 137
- **Updated:** 2026-12-02 11:21:45

## Objects

### messenger.formatters.personal_missions_formatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/formatters/personal_missions_formatters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "AsyncTokenQuestsSubFormatter", 
    "DEFAULT_MESSAGE", 
    "EOL", 
    "IEventsCache", 
    "IItemsCache", 
    "MessageData", 
    "NO_AWARD_LIST_FINISHED_QUEST", 
    "NO_AWARD_LIST_HONOR_POSTFIX", 
    "PM3_ROLE_TO_ICON_NAME", 
    "PMAdvancedCompletionFormatter", 
    "PMAdvancedQuestFormatter", 
    "PMBasicTokenQuestsFormatter", 
    "PMCardConditionsFormatter", 
    "PMCompletionFormatter", 
    "PMMedalsFormatter", 
    "PM_BRANCH", 
    "PersonalMissionsBasicFormatter", 
    "PersonalMissionsPointsTokensBonus", 
    "PersonalMissionsQuestAchievesFormatter", 
    "R", 
    "TokenQuestsSubFormatter", 
    "WaitItemsSyncFormatter", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "chain", 
    "constants", 
    "dependency", 
    "findFirst", 
    "first", 
    "g_settings", 
    "getDefaultMessage", 
    "getPMAdvancedOperationAndQuest", 
    "getPotapovQuestPopUps", 
    "getRewardsForQuests", 
    "i18n", 
    "int2roman", 
    "pm", 
    "re"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.AsyncTokenQuestsSubFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter", 
    "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.DEFAULT_MESSAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

defaultMessage

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.EOL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**




**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication, Store and Purchases

### messenger.formatters.personal_missions_formatters.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.personal_missions_formatters.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.personal_missions_formatters.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Vehicles

### messenger.formatters.personal_missions_formatters.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.personal_missions_formatters.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.personal_missions_formatters.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.MessageData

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.personal_missions_formatters.MessageData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.MessageData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.MessageData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MessageData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.MessageData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.MessageData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MessageData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.MessageData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.MessageData.data

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.personal_missions_formatters.MessageData"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.MessageData.settings

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.personal_missions_formatters.MessageData"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### messenger.formatters.personal_missions_formatters.NO_AWARD_LIST_FINISHED_QUEST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pm%s_campaign_finished_honor

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.NO_AWARD_LIST_HONOR_POSTFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

honor

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_OPERATION_COMPLETE_PATTERN", 
    "_PERSONAL_MISSIONS_HONOR_TEMPLATE", 
    "_PERSONAL_MISSIONS_OPERATION_TEMPLATE", 
    "_PMAdvancedCompletionFormatter__eventsCache", 
    "_PMAdvancedCompletionFormatter__getCampaignName", 
    "_PMAdvancedCompletionFormatter__getOperationName", 
    "_PM_COMPAING_PATTERN", 
    "_PM_OPERATIONS_PATTERN", 
    "_PM_TOKEN_QUEST_PATTERNS", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter", 
    "messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter._PMAdvancedCompletionFormatter__getCampaignName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter._PMAdvancedCompletionFormatter__getOperationName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter._isQuestOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_PMAdvancedQuestFormatter__MAX_AWARDS", 
    "_PMAdvancedQuestFormatter__PERSONAL_MISSIONS_ACHIEVES_CUSTOM_TEMPLATE", 
    "_PMAdvancedQuestFormatter__PM_PREFIX_PATTERN", 
    "_PMAdvancedQuestFormatter__QUEST_GROUP", 
    "_PMAdvancedQuestFormatter__TEMPLATE", 
    "_PMAdvancedQuestFormatter__TEMPLATE_AFFIRMATIVE", 
    "_PMAdvancedQuestFormatter__eventsCache", 
    "_PMAdvancedQuestFormatter__getButtonState", 
    "_PMAdvancedQuestFormatter__getMedalNotification", 
    "_PMAdvancedQuestFormatter__itemsCache", 
    "_PMAdvancedQuestFormatter__makeMessageData", 
    "_PMAdvancedQuestFormatter__packBonuses", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.WaitItemsSyncFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter._PMAdvancedQuestFormatter__getButtonState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter._PMAdvancedQuestFormatter__getMedalNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, chainName, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables

### messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter._PMAdvancedQuestFormatter__makeMessageData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, vehCDs, allVehs, operation, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter._PMAdvancedQuestFormatter__packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses, isOperationCompleted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter._isQuestOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_DEFAULT_TEMPLATE", 
    "_PMBasicTokenQuestsFormatter__PERSONAL_MISSIONS_CUSTOM_TEMPLATE", 
    "_PMBasicTokenQuestsFormatter__PM12_OPERATIONS_PATTERN", 
    "_PMBasicTokenQuestsFormatter__PM_TOKEN_QUEST_PATTERNS", 
    "_PMBasicTokenQuestsFormatter__REGEX_PATTERN_BADGE", 
    "_PMBasicTokenQuestsFormatter__TOKENS_NAME", 
    "_PMBasicTokenQuestsFormatter__eventsCache", 
    "_PMBasicTokenQuestsFormatter__formatSpecialMissions", 
    "_PMBasicTokenQuestsFormatter__getCamouflageGivenFor", 
    "_PMBasicTokenQuestsFormatter__getCamouflageUnlockedFor", 
    "_isQuestOfThisGroup", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter._PMBasicTokenQuestsFormatter__formatSpecialMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questIDs, pmQuestsIDs, message, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter._PMBasicTokenQuestsFormatter__getCamouflageGivenFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter._PMBasicTokenQuestsFormatter__getCamouflageUnlockedFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter._isQuestOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PMCardConditionsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.personal_progress.formatters.DetailedProgressFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PMCompletionFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BULLET", 
    "_PMCompletionFormatter__TANKMAN_BONUS_NAME", 
    "_processTokens", 
    "formatQuestAchieves"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PMCompletionFormatter._processTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMCompletionFormatter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PMCompletionFormatter.formatQuestAchieves

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMCompletionFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PMMedalsFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_extractAchievements", 
    "formatPopUpRecords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PMMedalsFormatter._extractAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMMedalsFormatter"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PMMedalsFormatter.formatPopUpRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.PMMedalsFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PM_BRANCH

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PersonalMissionsBasicFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_DEFAULT_TEMPLATE", 
    "_PersonalMissionsBasicFormatter__PM_PREFIX_PATTERN", 
    "_isQuestOfThisGroup", 
    "getPopUps"
  ], 
  "bases": [
    "messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PersonalMissionsBasicFormatter._isQuestOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.PersonalMissionsBasicFormatter"
}

### messenger.formatters.personal_missions_formatters.PersonalMissionsBasicFormatter.getPopUps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.PersonalMissionsBasicFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_format", 
    "formatValue", 
    "getTooltip", 
    "getUserName", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus._format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleSubset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus.formatValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.PersonalMissionsQuestAchievesFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_PersonalMissionsQuestAchievesFormatter__eventsCache", 
    "_processTokens"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

### messenger.formatters.personal_missions_formatters.PersonalMissionsQuestAchievesFormatter._processTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.PersonalMissionsQuestAchievesFormatter"
}

### messenger.formatters.personal_missions_formatters.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### messenger.formatters.personal_missions_formatters.TokenQuestsSubFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDossierPopUps", 
    "getPopUps", 
    "getQuestOfThisGroup"
  ], 
  "bases": [
    "messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.TokenQuestsSubFormatter._getDossierPopUps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierData, popUpRecords)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.TokenQuestsSubFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.TokenQuestsSubFormatter.getPopUps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.TokenQuestsSubFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.TokenQuestsSubFormatter.getQuestOfThisGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.TokenQuestsSubFormatter"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_WaitItemsSyncFormatter__onSyncCompleted", 
    "_WaitItemsSyncFormatter__registerHandler", 
    "_WaitItemsSyncFormatter__unregisterHandler", 
    "_itemsCache", 
    "_waitForSyncItems", 
    "isAsync"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__registerHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__unregisterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Social Features and Communication

### messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter._waitForSyncItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter.isAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Social Features and Communication

### messenger.formatters.personal_missions_formatters.chain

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

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.chain"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.personal_missions_formatters.chain"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.getDefaultMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (normal=, bold=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.getPMAdvancedOperationAndQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### messenger.formatters.personal_missions_formatters.getPotapovQuestPopUps

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (message, isQuestOfThisGroup)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### messenger.formatters.personal_missions_formatters.getRewardsForQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (message, questIDs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Social Features and Communication

### messenger.formatters.personal_missions_formatters.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

## Relationships

- messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter - **INHERITS** -> messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter._PMAdvancedQuestFormatter__getMedalNotification (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter.format (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter._PMAdvancedQuestFormatter__makeMessageData (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter._PMAdvancedQuestFormatter__packBonuses (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.PMAdvancedQuestFormatter._PMAdvancedQuestFormatter__getButtonState (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PersonalMissionsBasicFormatter - **INHERITS** -> messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.PersonalMissionsBasicFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.PersonalMissionsBasicFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PersonalMissionsBasicFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.PersonalMissionsBasicFormatter.getPopUps (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.chain - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.chain.from_iterable (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.chain - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.chain.next (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PM_BRANCH - **INHERITS** -> potapov_quests.PQ_BRANCH (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- messenger.formatters.personal_missions_formatters.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.IItemsCache - **DECLARES_PROPERTY** -> messenger.formatters.personal_missions_formatters.IItemsCache.waitForSync (Runtime property descriptor)
- messenger.formatters.personal_missions_formatters.IItemsCache - **DECLARES_PROPERTY** -> messenger.formatters.personal_missions_formatters.IItemsCache.items (Runtime property descriptor)
- messenger.formatters.personal_missions_formatters.IItemsCache - **DECLARES_PROPERTY** -> messenger.formatters.personal_missions_formatters.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- messenger.formatters.personal_missions_formatters.IItemsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IItemsCache.update (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IItemsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IItemsCache.fini (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IItemsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IItemsCache.init (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IItemsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IItemsCache.onDisconnected (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- messenger.formatters.personal_missions_formatters.TokenQuestsSubFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.ITokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.TokenQuestsSubFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.TokenQuestsSubFormatter._getDossierPopUps (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.TokenQuestsSubFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.TokenQuestsSubFormatter.getQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.TokenQuestsSubFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.TokenQuestsSubFormatter.getPopUps (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter - **INHERITS** -> messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter._PMAdvancedCompletionFormatter__getOperationName (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter.format (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.PMAdvancedCompletionFormatter._PMAdvancedCompletionFormatter__getCampaignName (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters - **IMPORTS** -> constants (Runtime module namespace reference)
- messenger.formatters.personal_missions_formatters.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_PROPERTY** -> messenger.formatters.personal_missions_formatters.IEventsCache.dailyQuests (Runtime property descriptor)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getGroups (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_PROPERTY** -> messenger.formatters.personal_missions_formatters.IEventsCache.prefetcher (Runtime property descriptor)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.fini (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getActiveQuests (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getAllQuests (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_PROPERTY** -> messenger.formatters.personal_missions_formatters.IEventsCache.questsProgress (Runtime property descriptor)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getCompensation (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getBattleQuests (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_PROPERTY** -> messenger.formatters.personal_missions_formatters.IEventsCache.isStarted (Runtime property descriptor)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getCurrentEvents (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.start (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getQuests (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getPremiumQuests (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getMotiveQuests (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getDailyQuests (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_PROPERTY** -> messenger.formatters.personal_missions_formatters.IEventsCache.waitForSync (Runtime property descriptor)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.stop (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getActionEntities (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getRankedQuests (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.init (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getAllEvents (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.clear (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getHiddenQuests (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getQuestByID (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getAffectedAction (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getProgressiveReward (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getRentAction (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getEvents (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getEconomicsAction (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getActions (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.update (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getPersonalMissions (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getItemAction (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getBoosterAction (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.IEventsCache - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.IEventsCache.getFutureEvents (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PersonalMissionsQuestAchievesFormatter - **INHERITS** -> messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.PersonalMissionsQuestAchievesFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.PersonalMissionsQuestAchievesFormatter._processTokens (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMMedalsFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.PMMedalsFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.PMMedalsFormatter._extractAchievements (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMMedalsFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.PMMedalsFormatter.formatPopUpRecords (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter - **INHERITS** -> messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__registerHandler (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__onSyncCompleted (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter.isAsync (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter._WaitItemsSyncFormatter__unregisterHandler (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.WaitItemsSyncFormatter._waitForSyncItems (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMCardConditionsFormatter - **INHERITS** -> gui.server_events.personal_progress.formatters.DetailedProgressFormatter (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus.getTooltip (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus._format (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus.formatValue (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus.isShowInGUI (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.PersonalMissionsPointsTokensBonus.getUserName (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters - **IMPORTS** -> re (Runtime module namespace reference)
- messenger.formatters.personal_missions_formatters.AsyncTokenQuestsSubFormatter - **INHERITS** -> messenger.formatters.service_channel.WaitItemsSyncFormatter (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.AsyncTokenQuestsSubFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.TokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.MessageData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.MessageData - **DECLARES_PROPERTY** -> messenger.formatters.personal_missions_formatters.MessageData.settings (Runtime property descriptor)
- messenger.formatters.personal_missions_formatters.MessageData - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.MessageData._make (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.MessageData - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.MessageData._replace (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.MessageData - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.MessageData._asdict (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.MessageData - **DECLARES_PROPERTY** -> messenger.formatters.personal_missions_formatters.MessageData.data (Runtime property descriptor)
- messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter - **INHERITS** -> messenger.formatters.token_quest_subformatters.AsyncTokenQuestsSubFormatter (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter._isQuestOfThisGroup (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter.format (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter._PMBasicTokenQuestsFormatter__formatSpecialMissions (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter._PMBasicTokenQuestsFormatter__getCamouflageGivenFor (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.PMBasicTokenQuestsFormatter._PMBasicTokenQuestsFormatter__getCamouflageUnlockedFor (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMCompletionFormatter - **INHERITS** -> messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- messenger.formatters.personal_missions_formatters.PMCompletionFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.PMCompletionFormatter._processTokens (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters.PMCompletionFormatter - **DECLARES_METHOD** -> messenger.formatters.personal_missions_formatters.PMCompletionFormatter.formatQuestAchieves (Runtime class dictionary)
- messenger.formatters.personal_missions_formatters - **IMPORTS** -> personal_missions (Runtime module namespace reference)