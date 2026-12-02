# holiday_ops.helpers.ho_piggy_bank_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.helpers.ho_piggy_bank_helper
- **Objects:** 139
- **Updated:** 2026-12-02 11:19:44

## Objects

### holiday_ops.helpers.ho_piggy_bank_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/helpers/ho_piggy_bank_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "GuestsQuestsConsts", 
    "IEventsCache", 
    "IHolidayOpsController", 
    "IItemsCache", 
    "List", 
    "PiggyBankConfigHelper", 
    "Set", 
    "_COLLECTION_TOKEN", 
    "absolute_import", 
    "dependency", 
    "first", 
    "getPiggyBankStatus", 
    "listvalues", 
    "typing", 
    "viewkeys"
  ]
}

### holiday_ops.helpers.ho_piggy_bank_helper.GuestsQuestsConsts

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

**Additional Topics:** Missions and Objectives

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache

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

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Battle Logic, Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Store and Purchases

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Progression and Economy

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Progression and Economy, Timers and Scheduling

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Hangar and Garage

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Maps and Environment

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Hangar and Garage

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Hangar and Garage

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Battle Interface and HUD

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Missions and Objectives

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Hangar and Garage

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Battle Interface and HUD

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, User Interface

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache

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

### holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache"
}

**Additional Topics:** Vehicles

### holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache"
}

**Additional Topics:** Client-Server Communication

### holiday_ops.helpers.ho_piggy_bank_helper.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### holiday_ops.helpers.ho_piggy_bank_helper.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.List"
}

### holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getHOGuestsQuestsConfig", 
    "getMaxCollectingResources", 
    "getTokensRewardsIDs", 
    "questsFilter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper.getHOGuestsQuestsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper"
}

**Additional Topics:** Missions and Objectives, Resources and Configuration

### holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper.getMaxCollectingResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questsTokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper.getTokensRewardsIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper"
}

**Additional Topics:** Progression and Economy, Resources and Configuration

### holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper.questsFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper"
}

**Additional Topics:** Missions and Objectives, Resources and Configuration

### holiday_ops.helpers.ho_piggy_bank_helper.Set

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

### holiday_ops.helpers.ho_piggy_bank_helper.Set._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.Set"
}

### holiday_ops.helpers.ho_piggy_bank_helper._COLLECTION_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ho_piggy_bank_resource_collecting

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### holiday_ops.helpers.ho_piggy_bank_helper.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.ho_piggy_bank_helper.getPiggyBankStatus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.ho_piggy_bank_helper.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.ho_piggy_bank_helper.viewkeys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- holiday_ops.helpers.ho_piggy_bank_helper.Set - **INHERITS** -> __builtin__.set (Runtime class __bases__)
- holiday_ops.helpers.ho_piggy_bank_helper.Set - **INHERITS** -> typing.MutableSet (Runtime class __bases__)
- holiday_ops.helpers.ho_piggy_bank_helper.Set - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.Set._gorg (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- holiday_ops.helpers.ho_piggy_bank_helper.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- holiday_ops.helpers.ho_piggy_bank_helper.List - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.List._gorg (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper.questsFilter (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper.getHOGuestsQuestsConfig (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper.getMaxCollectingResources (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper.getTokensRewardsIDs (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache.items (Runtime property descriptor)
- holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache.update (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache.init (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.GuestsQuestsConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_piggy_bank_helper - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.dailyQuests (Runtime property descriptor)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getGroups (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.prefetcher (Runtime property descriptor)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.fini (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getActiveQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getAllQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.questsProgress (Runtime property descriptor)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getCompensation (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getBattleQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.isStarted (Runtime property descriptor)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getCurrentEvents (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.start (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getPremiumQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getMotiveQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getDailyQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.waitForSync (Runtime property descriptor)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.stop (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getActionEntities (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getRankedQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.init (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getAllEvents (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getHiddenQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getQuestByID (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getAffectedAction (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getProgressiveReward (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getRentAction (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getEvents (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getEconomicsAction (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getActions (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.update (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getPersonalMissions (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getItemAction (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getBoosterAction (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getFutureEvents (Runtime class dictionary)