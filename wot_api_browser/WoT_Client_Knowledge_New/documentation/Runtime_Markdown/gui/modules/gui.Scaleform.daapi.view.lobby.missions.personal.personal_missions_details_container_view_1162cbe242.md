# gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view
- **Objects:** 141
- **Updated:** 2026-12-02 11:01:36

## Objects

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/missions/personal/personal_missions_details_container_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "GLOBAL_FLAG", 
    "IEventsCache", 
    "ILobbyContext", 
    "LobbySubView", 
    "PM_BRANCH", 
    "PM_SUIT_OP_PLUGIN_ERR_RESPONSE", 
    "PM_SWITCHES", 
    "PersonalMissionDetailsContainerView", 
    "PersonalMissionDetailsContainerViewMeta", 
    "PersonalMissionsEvent", 
    "SystemMessages", 
    "_logger", 
    "absolute_import", 
    "decorators", 
    "dependency", 
    "events", 
    "getDetailedMissionData", 
    "getMapRegionTooltipData", 
    "getTutorialGlobalStorage", 
    "isBranchesStarted", 
    "isSuitableBranchForPawn", 
    "logging", 
    "methodcaller", 
    "quests_proc", 
    "switchCampaign", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.GLOBAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BADGE_PAGE_HAS_NEW_SUFFIX_BADGE", 
    "COLLECTIBLE_VEHICLE_PREVIEW_ENABLED", 
    "DOGTAGS_ENABLED", 
    "HANGAR_VEH_POST_PROGRESSION_PURCHASABLE", 
    "HAVE_NEW_ANIMATED_DOGTAG", 
    "HAVE_NEW_BADGE", 
    "HAVE_NEW_SUFFIX_BADGE", 
    "LOBBY_MENU_ITEM_MANUAL", 
    "MAY_PAWN_PERSONAL_MISSION", 
    "RESEARCH_VEH_POST_PROGRESSION_PURCHASABLE", 
    "UNLOCKED_3D_CUSTOMIZATION", 
    "VEH_POST_PROGRESSION_ENABLED", 
    "VISITED_ACHIEVEMENTS_FROM_NOTIFICATION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache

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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.LobbySubView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "setEnvironment"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.LobbySubView.setEnvironment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.LobbySubView"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PM_BRANCH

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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PM_SUIT_OP_PLUGIN_ERR_RESPONSE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

WRONG_OPERATION

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PM_SWITCHES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_SWITCHES"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_PersonalMissionDetailsContainerView__getQuests", 
    "_PersonalMissionDetailsContainerView__handleDetailsClose", 
    "_PersonalMissionDetailsContainerView__setData", 
    "_PersonalMissionDetailsContainerView__setMayPawnForQuest", 
    "_discardMission", 
    "_dispose", 
    "_eventsCache", 
    "_initialize", 
    "_invalidate", 
    "_lobbyCtx", 
    "_onProgressUpdated", 
    "_onSettingsChanged", 
    "_pauseMission", 
    "_pawnMission", 
    "_populate", 
    "_processMission", 
    "_selectMission", 
    "changePage", 
    "closeView", 
    "discardMission", 
    "obtainAward", 
    "onPauseClick", 
    "requestMissionData", 
    "retryMission", 
    "startMission", 
    "useSheet"
  ], 
  "bases": [
    "gui.Scaleform.daapi.LobbySubView", 
    "gui.Scaleform.daapi.view.meta.PersonalMissionDetailsContainerViewMeta.PersonalMissionDetailsContainerViewMeta"
  ]
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._PersonalMissionDetailsContainerView__getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._PersonalMissionDetailsContainerView__handleDetailsClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._PersonalMissionDetailsContainerView__setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._PersonalMissionDetailsContainerView__setMayPawnForQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._discardMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._initialize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._invalidate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._onProgressUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._pauseMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._pawnMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._processMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._selectMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.changePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.closeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.discardMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.obtainAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.onPauseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.requestMissionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.retryMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.startMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.useSheet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "discardMission", 
    "obtainAward", 
    "onPauseClick", 
    "retryMission", 
    "startMission", 
    "useSheet"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BaseMissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta"
  ]
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta.discardMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta.obtainAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta.onPauseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta.retryMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta.startMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta.useSheet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionsEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "NEXT_QUEST_SELECTED", 
    "ON_AWARD_SCEEN_CLOSE", 
    "ON_AWARD_SCEEN_OPEN", 
    "ON_DETAILS_VIEW_CLOSE", 
    "ON_DETAILS_VIEW_OPEN", 
    "UPDATE_AWARD_SCREEN"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view._logger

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

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.getDetailedMissionData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.getMapRegionTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (state, quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.getTutorialGlobalStorage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.isBranchesStarted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*branches)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.isSuitableBranchForPawn

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.methodcaller

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

methodcaller(name, ...) --> methodcaller object

Return a callable object that calls the given method on its operand.
After f = methodcaller('name'), the call f(r) returns r.name().
After g = methodcaller('name', 'date', foo=1), the call g(r) returns
r.name('date', foo=1).

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.switchCampaign

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PM_SWITCHES - **INHERITS** -> potapov_quests.PQ_SWITCHES (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView - **INHERITS** -> gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView - **INHERITS** -> gui.Scaleform.daapi.view.meta.PersonalMissionDetailsContainerViewMeta.PersonalMissionDetailsContainerViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.retryMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._PersonalMissionDetailsContainerView__getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._processMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.discardMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.onPauseClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._PersonalMissionDetailsContainerView__handleDetailsClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._pauseMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._discardMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.startMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._selectMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._pawnMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.requestMissionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.useSheet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.changePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._onProgressUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._PersonalMissionDetailsContainerView__setMayPawnForQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView._PersonalMissionDetailsContainerView__setData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerView.obtainAward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.LobbySubView - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.LobbySubView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.LobbySubView.setEnvironment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PM_BRANCH - **INHERITS** -> potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionsEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.methodcaller - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.meta.BaseMissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta.retryMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta.startMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta.useSheet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta.obtainAward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta.discardMission (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.PersonalMissionDetailsContainerViewMeta.onPauseClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.prefetcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.questsProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getRentAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getItemAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view - **IMPORTS** -> gui.shared.gui_items.processors.quests (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.GLOBAL_FLAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.missions.personal.personal_missions_details_container_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)