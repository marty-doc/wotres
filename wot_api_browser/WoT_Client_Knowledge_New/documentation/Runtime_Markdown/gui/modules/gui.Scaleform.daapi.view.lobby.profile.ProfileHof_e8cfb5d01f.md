# gui.Scaleform.daapi.view.lobby.profile.ProfileHof

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.profile.ProfileHof
- **Objects:** 163
- **Updated:** 2026-12-02 11:01:43

## Objects

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/profile/ProfileHof.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "BigWorld", 
    "DialogsInterface", 
    "EVENT_BUS_SCOPE", 
    "IEventsCache", 
    "IWebController", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "MENU", 
    "PROFILE_CONSTANTS", 
    "ProfileHof", 
    "ProfileHofMeta", 
    "R", 
    "SFViewLoadParams", 
    "VIEW_ALIAS", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "createHofWebHandlers", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "getHofAchievementsRatingUrl", 
    "getHofDisabledKeys", 
    "getHofVehiclesRatingUrl", 
    "i18n", 
    "icons", 
    "isHofButtonNew", 
    "onServerSettingsChange", 
    "partial", 
    "setHofButtonOld"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache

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

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2537, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER_BONUS_BOOSTER_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_FL_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_XP", 
    "BOOSTER_BONUS_ENUM", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_ENUM", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_REPAIR", 
    "BOOSTER_DESCRIPTION_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_EFFECTTIME", 
    "BOOSTER_DESCRIPTION_EFFECTVALUETIME", 
    "BOOSTER_DESCRIPTION_ENUM", 
    "BOOSTER_INFLUENCE_BOOSTER_CREDITS", 
    "BOOSTER_INFLUENCE_BOOSTER_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FL_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_XP", 
    "BOOSTER_INFLUENCE_ENUM", 
    "BOOSTER_LABEL_BOOSTER_CREDITS", 
    "BOOSTER_LABEL_BOOSTER_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_XP", 
    "BOOSTER_LIMIT_BOOSTER_FL_XP", 
    "BOOSTER_LIMIT_ENUM", 
    "BOOSTER_QUALITY_BIG", 
    "BOOSTER_QUALITY_ENUM", 
    "BOOSTER_QUALITY_MEDIUM", 
    "BOOSTER_QUALITY_SMALL", 
    "BOOSTER_USERNAME_BOOSTER_CREDITS", 
    "BOOSTER_USERNAME_BOOSTER_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_FL_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_REPAIR", 
    "BOOSTER_USERNAME_BOOSTER_XP", 
    "BOOSTER_USERNAME_ENUM", 
    "BROWSER_CUSTOMTITLE_ENUM", 
    "BROWSER_CUSTOMTITLE_FORT_CONGRATULATION", 
    "BROWSER_CUSTOMTITLE_FORT_OFFENSIVERESULT", 
    "BROWSER_DATAUNAVAILABLE_DESCRIPTION", 
    "BROWSER_DATAUNAVAILABLE_HEADER", 
    "BROWSER_WINDOW_TITLE", 
    "CAROUSELFILTER_IGR", 
    "CAROUSEL_TANK_FILTER_ALL", 
    "CAROUSEL_TANK_FILTER_ASSAULT", 
    "CAROUSEL_TANK_FILTER_AT_SPG", 
    "CAROUSEL_TANK_FILTER_BREAK", 
    "CAROUSEL_TANK_FILTER_CANINSTALLATTACHMENTS", 
    "CAROUSEL_TANK_FILTER_HEAVYTANK", 
    "CAROUSEL_TANK_FILTER_LIGHTTANK", 
    "CAROUSEL_TANK_FILTER_MEDIUMTANK", 
    "CAROUSEL_TANK_FILTER_OWN3DSTYLE", 
    "CAROUSEL_TANK_FILTER_READY", 
    "CAROUSEL_TANK_FILTER_SCOUT", 
    "CAROUSEL_TANK_FILTER_SNIPER", 
    "CAROUSEL_TANK_FILTER_SPG", 
    "CAROUSEL_TANK_FILTER_SUPPORT", 
    "CAROUSEL_TANK_FILTER_UNIVERSAL", 
    "CENTERISAVAILABLE", 
    "CENTERISUNAVAILABLE", 
    "CLASSES_ANYTYPE", 
    "CLASSES_AT_SPG", 
    "CLASSES_HEAVYTANK", 
    "CLASSES_LIGHTTANK", 
    "CLASSES_MEDIUMTANK", 
    "CLASSES_SHORT_ALLIANCE_FRANCE", 
    "CLASSES_SHORT_ALLIANCE_GERMANY", 
    "CLASSES_SHORT_ALLIANCE_USA", 
    "CLASSES_SHORT_ALLIANCE_USSR", 
    "CLASSES_SHORT_AT_SPG", 
    "CLASSES_SHORT_ENUM", 
    "CLASSES_SHORT_HEAVYTANK", 
    "CLASSES_SHORT_LIGHTTANK", 
    "CLASSES_SHORT_MEDIUMTANK", 
    "CLASSES_SHORT_SPG", 
    "CLASSES_SPG", 
    "COMMON_PREMIUMBUY", 
    "COMMON_PREMIUMCONTINUE", 
    "CONTEXTMENU_ACCEPTINVITATIONTOSQUAD", 
    "CONTEXTMENU_ADDTOFRIENDS", 
    "CONTEXTMENU_ADDTOIGNORED", 
    "CONTEXTMENU_APPEAL", 
    "CONTEXTMENU_ASSIGNOFFICER", 
    "CONTEXTMENU_ASSIGNPRIVATE", 
    "CONTEXTMENU_BOT", 
    "CONTEXTMENU_BOTNOACTIONS", 
    "CONTEXTMENU_BUY", 
    "CONTEXTMENU_BUYANDEQUIP", 
    "CONTEXTMENU_BUYORTRADEIN", 
    "CONTEXTMENU_CANCELBUY", 
    "CONTEXTMENU_CLANINFO", 
    "CONTEXTMENU_COMMENDBACK", 
    "CONTEXTMENU_COMMENDFIRST", 
    "CONTEXTMENU_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.PROFILE_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "HOF_ACHIEVEMENTS_BUTTON", 
    "HOF_RESULTS_EXCLUSION", 
    "HOF_RESULTS_HIDE", 
    "HOF_RESULTS_INCLUSION", 
    "HOF_RESULTS_SHOW", 
    "HOF_SPECIAL_CASES", 
    "HOF_VEHICLES_BUTTON", 
    "HOF_VIEW_RATING_BUTTON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_ProfileHof__getCountersList", 
    "_ProfileHof__getRatingStatus", 
    "_ProfileHof__makeRequest", 
    "_ProfileHof__onServerSettingChanged", 
    "_ProfileHof__openHofBrowserView", 
    "_ProfileHof__refreshRequest", 
    "_bgPath", 
    "_buttonsWithCounter", 
    "_clansController", 
    "_dispose", 
    "_errorsStatusMap", 
    "_eventsCache", 
    "_populate", 
    "_requestRetriesCount", 
    "_retryDelay", 
    "changeStatus", 
    "onSectionActivated", 
    "showAchievementsRating", 
    "showVehiclesRating"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ProfileHofMeta.ProfileHofMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof._ProfileHof__getCountersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof._ProfileHof__getRatingStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof._ProfileHof__makeRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof._ProfileHof__onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof._ProfileHof__openHofBrowserView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof._ProfileHof__refreshRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof.changeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof.onSectionActivated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof.showAchievementsRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof.showVehiclesRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "as_hideServiceViewS", 
    "as_hideWaitingS", 
    "as_setBackgroundS", 
    "as_setBtnCountersS", 
    "as_setStatusS", 
    "as_showServiceViewS", 
    "as_showWaitingS", 
    "changeStatus", 
    "showAchievementsRating", 
    "showVehiclesRating"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileSection.ProfileSection"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta.as_hideServiceViewS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta.as_hideWaitingS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta.as_setBackgroundS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta.as_setBtnCountersS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, counters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta.as_setStatusS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta.as_showServiceViewS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, header, description)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta.as_showWaitingS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, description)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta.changeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta.showAchievementsRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta.showVehiclesRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileHof.SFViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.createHofWebHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.getHofAchievementsRatingUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.getHofDisabledKeys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.getHofVehiclesRatingUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.isHofButtonNew

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (buttonID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.onServerSettingsChange

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (browserView, diff)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileHof.setHofButtonOld

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (buttonID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.addListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.getAccountProfile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.requestUsers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.getClanCommonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.getClanDbID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.isLoggedOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.login (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.removeListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.getLimits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.getClanDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.resyncLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.getWebRequester (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.changeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.getStateID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.onStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.ProfileSection.ProfileSection (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta.as_setStatusS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta.showVehiclesRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta.as_showWaitingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta.changeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta.as_hideServiceViewS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta.as_showServiceViewS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta.as_hideWaitingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta.as_setBackgroundS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta.as_setBtnCountersS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHofMeta.showAchievementsRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof - **INHERITS** -> gui.Scaleform.daapi.view.meta.ProfileHofMeta.ProfileHofMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof._ProfileHof__refreshRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof._ProfileHof__openHofBrowserView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof._ProfileHof__makeRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof._ProfileHof__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof.showAchievementsRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof.onSectionActivated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof._ProfileHof__getCountersList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof._ProfileHof__getRatingStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof.changeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.ProfileHof.showVehiclesRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.prefetcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.questsProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getRentAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getItemAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.profile.ProfileHof.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof.PROFILE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.ProfileHof - **IMPORTS** -> BigWorld (Runtime module namespace reference)