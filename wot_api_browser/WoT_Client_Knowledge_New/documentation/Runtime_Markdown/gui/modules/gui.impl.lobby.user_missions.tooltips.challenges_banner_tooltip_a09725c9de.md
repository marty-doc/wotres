# gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip
- **Objects:** 127
- **Updated:** 2026-12-02 11:13:57

## Objects

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/tooltips/challenges_banner_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ChallengeMissionUIDataPacker", 
    "ChallengesBannerTooltip", 
    "ChallengesBannerTooltipModel", 
    "IChallengesController", 
    "IEventsCache", 
    "R", 
    "TIME_BEFORE_END_OF_EXPIRATION", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getBonusPacker", 
    "_packBonuses", 
    "_packPostBattleConds", 
    "pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.BattleQuestUIDataPacker"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker._getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker._packPostBattleConds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker.pack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_ChallengesBannerTooltip__challenges", 
    "_ChallengesBannerTooltip__eventsCache", 
    "_ChallengesBannerTooltip__fillInfo", 
    "_ChallengesBannerTooltip__getTimer", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip._ChallengesBannerTooltip__fillInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip._ChallengesBannerTooltip__getTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Timers and Scheduling

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getChallengeName", 
    "getCompletedMissions", 
    "getMissionType", 
    "getRemainingAttempts", 
    "getTime", 
    "getTotalMissions", 
    "mission", 
    "setChallengeName", 
    "setCompletedMissions", 
    "setRemainingAttempts", 
    "setTime", 
    "setTotalMissions"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.getChallengeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.getCompletedMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.getMissionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.getRemainingAttempts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.getTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.getTotalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.mission

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.setChallengeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.setCompletedMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.setRemainingAttempts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.setTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.setTotalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "activateChallenge", 
    "activeChallengeID", 
    "availableChallenges", 
    "challengesAvailableForCompletions", 
    "getChallenge", 
    "getChallengeProgress", 
    "getNearestChallengeFinishTime", 
    "getSoonEndingChallenges", 
    "getSoonEndingChallengesForCompletions", 
    "getSortedChallenges", 
    "getTimeToNearestChallengeEnd", 
    "getTimeToUpdateAvailableChallenges", 
    "isChallengeCompleted", 
    "isEnabled", 
    "isEnoughMoneyForRestart", 
    "iterChallenges", 
    "onActiveChallengeChanged", 
    "onChallengesClientUpdated", 
    "onChallengesSettingsChanged", 
    "restartChallenge", 
    "surrenderChallenge", 
    "systemConfig"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.activateChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.activeChallengeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.availableChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.challengesAvailableForCompletions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getChallengeProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getNearestChallengeFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenges)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getSoonEndingChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getSoonEndingChallengesForCompletions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getSortedChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getTimeToNearestChallengeEnd

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getTimeToUpdateAvailableChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.isChallengeCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.isEnoughMoneyForRestart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challenge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.iterChallenges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.restartChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID, isFree)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.surrenderChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, challengeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Graphics and Rendering

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.systemConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Store and Purchases

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.TIME_BEFORE_END_OF_EXPIRATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

86460

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl"
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl"
}

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.getTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.mission (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.setTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.getRemainingAttempts (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.setCompletedMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.setRemainingAttempts (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.getTotalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.setChallengeName (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.setTotalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.getMissionType (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.getChallengeName (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltipModel.getCompletedMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker - **INHERITS** -> gui.shared.missions.packers.events.BattleQuestUIDataPacker (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker._packBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker._getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker.pack (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengeMissionUIDataPacker._packPostBattleConds (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip._ChallengesBannerTooltip__fillInfo (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ChallengesBannerTooltip._ChallengesBannerTooltip__getTimer (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.isEnoughMoneyForRestart (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getSoonEndingChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getSortedChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.isChallengeCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.systemConfig (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getSoonEndingChallengesForCompletions (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getNearestChallengeFinishTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.surrenderChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.iterChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.restartChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getChallengeProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getTimeToNearestChallengeEnd (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.challengesAvailableForCompletions (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.activeChallengeID (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.availableChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.activateChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getTimeToUpdateAvailableChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IChallengesController.getChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.tooltips.challenges_banner_tooltip.IEventsCache.getFutureEvents (Runtime class dictionary)