# holiday_ops.helpers.ho_level_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.helpers.ho_level_helper
- **Objects:** 151
- **Updated:** 2026-12-02 11:19:43

## Objects

### holiday_ops.helpers.ho_level_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "HolidayOpsAtmospherePresenter", 
    "IEventsCache", 
    "IHolidayOpsController", 
    "LevelInfo", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "first", 
    "getHOGeneralConfig", 
    "getHORecruitInfo", 
    "getLevelIndexes", 
    "ho_constants", 
    "holiday_ops", 
    "logging", 
    "range", 
    "typing"
  ]
}

### holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_HolidayOpsAtmospherePresenter__hoController", 
    "getAtmosphereLevelLimits", 
    "getAtmosphereMaxLevelLimit", 
    "getLevel", 
    "getLevelProgress", 
    "getMaxLevel", 
    "getNextLevel", 
    "getPointsLimitByLevel", 
    "getReachedLevel", 
    "getTotalAtmospherePoints", 
    "isMaxLevel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getAtmosphereLevelLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter"
}

### holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getAtmosphereMaxLevelLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter"
}

### holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter"
}

### holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter"
}

### holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter"
}

### holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getNextLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter"
}

### holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getPointsLimitByLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter"
}

### holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getReachedLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter"
}

### holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getTotalAtmospherePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter"
}

### holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache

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

### holiday_ops.helpers.ho_level_helper.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_level_helper.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_level_helper.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_level_helper.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_level_helper.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Battle Logic, Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_level_helper.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_level_helper.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_level_helper.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_level_helper.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_level_helper.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_level_helper.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Store and Purchases

### holiday_ops.helpers.ho_level_helper.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Progression and Economy

### holiday_ops.helpers.ho_level_helper.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_level_helper.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_level_helper.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_level_helper.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_level_helper.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_level_helper.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_level_helper.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_level_helper.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_level_helper.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_level_helper.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Progression and Economy, Timers and Scheduling

### holiday_ops.helpers.ho_level_helper.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers, Missions and Objectives

### holiday_ops.helpers.ho_level_helper.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Events and Handlers

### holiday_ops.helpers.ho_level_helper.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController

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

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Hangar and Garage

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Maps and Environment

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Hangar and Garage

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Hangar and Garage

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Battle Interface and HUD

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Missions and Objectives

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Resources and Configuration, XML and Game Configuration

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Hangar and Garage

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Social Features and Communication

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Battle Interface and HUD

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, User Interface

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.helpers.ho_level_helper.LevelInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_LevelInfo__bonusProcessing", 
    "_LevelInfo__bonuses", 
    "_LevelInfo__eventsCache", 
    "_LevelInfo__hoController", 
    "_LevelInfo__level", 
    "_LevelInfo__questID", 
    "_LevelInfo__tankmanInfo", 
    "_LevelInfo__tankmanToken", 
    "getBonuses", 
    "getTankmanInfo", 
    "hasTankSlot", 
    "hasTankman", 
    "isAchieved", 
    "isCurrent", 
    "isLastLevel", 
    "isQuestCompleted", 
    "level", 
    "updateBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_level_helper.LevelInfo._LevelInfo__bonusProcessing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.LevelInfo"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.helpers.ho_level_helper.LevelInfo.getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.LevelInfo"
}

### holiday_ops.helpers.ho_level_helper.LevelInfo.getTankmanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.LevelInfo"
}

**Additional Topics:** Vehicles

### holiday_ops.helpers.ho_level_helper.LevelInfo.hasTankSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.LevelInfo"
}

**Additional Topics:** Vehicles

### holiday_ops.helpers.ho_level_helper.LevelInfo.hasTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.LevelInfo"
}

**Additional Topics:** Vehicles

### holiday_ops.helpers.ho_level_helper.LevelInfo.isAchieved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.LevelInfo"
}

### holiday_ops.helpers.ho_level_helper.LevelInfo.isCurrent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.LevelInfo"
}

### holiday_ops.helpers.ho_level_helper.LevelInfo.isLastLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.LevelInfo"
}

### holiday_ops.helpers.ho_level_helper.LevelInfo.isQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.LevelInfo"
}

**Additional Topics:** Missions and Objectives

### holiday_ops.helpers.ho_level_helper.LevelInfo.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.LevelInfo"
}

### holiday_ops.helpers.ho_level_helper.LevelInfo.updateBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.LevelInfo"
}

### holiday_ops.helpers.ho_level_helper._logger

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

### holiday_ops.helpers.ho_level_helper.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.ho_level_helper.getHOGeneralConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### holiday_ops.helpers.ho_level_helper.getHORecruitInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (recruitID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.ho_level_helper.getLevelIndexes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.helpers.ho_level_helper.range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### holiday_ops.helpers.ho_level_helper.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.range"
}

### holiday_ops.helpers.ho_level_helper.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.range"
}

### holiday_ops.helpers.ho_level_helper.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_level_helper.range"
}

### holiday_ops.helpers.ho_level_helper.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_level_helper.range"
}

### holiday_ops.helpers.ho_level_helper.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_level_helper.range"
}

### holiday_ops.helpers.ho_level_helper.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_level_helper.range"
}

## Relationships

- holiday_ops.helpers.ho_level_helper.LevelInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_level_helper.LevelInfo - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.LevelInfo.getTankmanInfo (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.LevelInfo - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.LevelInfo.updateBonuses (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.LevelInfo - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.LevelInfo.hasTankman (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.LevelInfo - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.LevelInfo.isCurrent (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.LevelInfo - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.LevelInfo.getBonuses (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.LevelInfo - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.LevelInfo.isAchieved (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.LevelInfo - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.LevelInfo.isLastLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.LevelInfo - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.LevelInfo._LevelInfo__bonusProcessing (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.LevelInfo - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.LevelInfo.isQuestCompleted (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.LevelInfo - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.LevelInfo.level (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.LevelInfo - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.LevelInfo.hasTankSlot (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getAtmosphereMaxLevelLimit (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getReachedLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getLevelProgress (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getMaxLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.isMaxLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getPointsLimitByLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getAtmosphereLevelLimits (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getTotalAtmospherePoints (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getNextLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper - **IMPORTS** -> logging (Runtime module namespace reference)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_level_helper.IEventsCache.dailyQuests (Runtime property descriptor)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getGroups (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_level_helper.IEventsCache.prefetcher (Runtime property descriptor)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.fini (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getActiveQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getAllQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_level_helper.IEventsCache.questsProgress (Runtime property descriptor)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getCompensation (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getBattleQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_level_helper.IEventsCache.isStarted (Runtime property descriptor)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getCurrentEvents (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.start (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getPremiumQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getMotiveQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getDailyQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_level_helper.IEventsCache.waitForSync (Runtime property descriptor)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.stop (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getActionEntities (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getRankedQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.init (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getAllEvents (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getHiddenQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getQuestByID (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getAffectedAction (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getProgressiveReward (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getRentAction (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getEvents (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getEconomicsAction (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getActions (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.update (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getPersonalMissions (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getItemAction (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getBoosterAction (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IEventsCache.getFutureEvents (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.helpers.ho_level_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.helpers.ho_level_helper.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- holiday_ops.helpers.ho_level_helper.range - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.range.count (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.range - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.range.index (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.range - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_level_helper.range.stop (Runtime property descriptor)
- holiday_ops.helpers.ho_level_helper.range - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_level_helper.range.start (Runtime property descriptor)
- holiday_ops.helpers.ho_level_helper.range - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_level_helper.range.step (Runtime property descriptor)
- holiday_ops.helpers.ho_level_helper.range - **DECLARES_METHOD** -> holiday_ops.helpers.ho_level_helper.range._newrange__getitem_slice (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper - **IMPORTS** -> holiday_ops_common.items.holiday_ops (Runtime module namespace reference)
- holiday_ops.helpers.ho_level_helper - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops.helpers.ho_level_helper - **IMPORTS** -> holiday_ops_common.ho_constants (Runtime module namespace reference)