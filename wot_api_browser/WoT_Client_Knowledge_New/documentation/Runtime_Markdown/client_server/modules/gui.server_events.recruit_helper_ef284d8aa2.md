# gui.server_events.recruit_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.server_events.recruit_helper
- **Objects:** 350
- **Updated:** 2026-12-02 11:16:22

## Objects

### gui.server_events.recruit_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/server_events/recruit_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "AccountSettings", 
    "CustomCrew", 
    "EMPTY_STRING", 
    "ENDLESS_TOKEN_TIME", 
    "IEventsCache", 
    "INDICES", 
    "MAX_SKILL_LEVEL", 
    "NONE_INDEX", 
    "NationNames", 
    "PERSONAL_MISSIONS", 
    "QUESTS", 
    "R", 
    "RECRUITS_NOTIFICATIONS", 
    "RecruitGroupID", 
    "RecruitSourceID", 
    "SoftException", 
    "TOOLTIPS", 
    "Tankman", 
    "TankmanDescr", 
    "_BASE_NAME", 
    "_BaseRecruitInfo", 
    "_INCREASE_LIMIT_LOGIN", 
    "_NEW_SKILL", 
    "_QuestRecruitInfo", 
    "_TANKMAN_ICON", 
    "_TANKMAN_NAME", 
    "_TANKWOMAN_ICON", 
    "_TANKWOMAN_LEARNT_SKILLS", 
    "_TANKWOMAN_ROLE_LEVEL", 
    "_TokenRecruitInfo", 
    "_getRecruitInfoFromQuest", 
    "_getRecruitInfoFromToken", 
    "_ms", 
    "backport", 
    "dependency", 
    "findFirst", 
    "first", 
    "getAllRecruitsInfo", 
    "getNewRecruits", 
    "getNewRecruitsCounter", 
    "getRecruitIDs", 
    "getRecruitInfo", 
    "getSourceIdFromQuest", 
    "getTankmanRewardQuests", 
    "removeRecruitForVisit", 
    "replaceHyphenToUnderscore", 
    "setNewRecruitVisited", 
    "skills_constants", 
    "tankmen", 
    "typing", 
    "updateNegative", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.AccountSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Events and Handlers

### gui.server_events.recruit_helper.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Events and Handlers

### gui.server_events.recruit_helper.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Controls and Input

### gui.server_events.recruit_helper.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.server_events.recruit_helper.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.CustomCrew

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "OFFSPRING", 
    "SABATON", 
    "TAG_MAP", 
    "WITCHES", 
    "YHA", 
    "getCrewName", 
    "getTankmanCrewName", 
    "hasTagInTankmen"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.CustomCrew.getCrewName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationID, groupID, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.CustomCrew"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.CustomCrew.getTankmanCrewName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tankmanDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.CustomCrew"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.CustomCrew.hasTagInTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tankmanDescr, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.CustomCrew"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.EMPTY_STRING

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.server_events.recruit_helper.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.MAX_SKILL_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.NONE_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

15

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.PERSONAL_MISSIONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 264, 
  "attribute_names": [
    "ALLIANCE_0_DETAILS", 
    "ALLIANCE_0_NAME", 
    "ALLIANCE_1_DETAILS", 
    "ALLIANCE_1_NAME", 
    "ALLIANCE_2_DETAILS", 
    "ALLIANCE_2_NAME", 
    "ALLIANCE_3_DETAILS", 
    "ALLIANCE_3_NAME", 
    "ALLIANCE_ALL_DETAILS_ENUM", 
    "ALLIANCE_ALL_NAME_ENUM", 
    "AWARDSSCREEN_ACCEPTBTN_LABEL", 
    "AWARDSSCREEN_CLOSEBTN_LABEL", 
    "AWARDSSCREEN_DESCRIPTION_EMAILCONFIRMATION", 
    "AWARDSSCREEN_HEADER", 
    "AWARDSSCREEN_HEADEREXTRA", 
    "AWARDSSCREEN_HEADER_FULLYCOMPLETED", 
    "AWARDSVIEW_CLOSEBTN_LABEL", 
    "AWARDSVIEW_DESCRIPTION", 
    "AWARDSVIEW_MAINAWARDS_TITLE", 
    "AWARDSVIEW_VEHICLEAWARD_MAINAWARD", 
    "BONUS_DESCR_ALL_ENUM", 
    "BONUS_DESCR_ATTEMPTS_CARD", 
    "BONUS_DESCR_ATTEMPTS_POSTBATTLE", 
    "BONUS_DESCR_PROGRESS_CARD", 
    "BONUS_DESCR_PROGRESS_POSTBATTLE", 
    "BONUS_MULTIPLIER_ATTEMPTS", 
    "BONUS_MULTIPLIER_PROGRESS", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE0", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE1", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE2", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE3", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE_ENUM", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TITLE", 
    "CONDITIONS_BATTLESLEFT_BOTTOMLABEL", 
    "CONDITIONS_BIATHLON_LABEL_ADD", 
    "CONDITIONS_BIATHLON_LABEL_MAIN", 
    "CONDITIONS_COMPLETED_BOTTOMLABEL", 
    "CONDITIONS_COUNTER_LABEL_ADD", 
    "CONDITIONS_COUNTER_LABEL_MAIN", 
    "CONDITIONS_CURRENTPROGRESS_BOTTOMLABEL", 
    "CONDITIONS_FAILED_BOTTOMLABEL", 
    "CONDITIONS_LIMITED_LABEL_ADD", 
    "CONDITIONS_LIMITED_LABEL_MAIN", 
    "CONDITIONS_LIMITER_LABEL", 
    "CONDITIONS_LIMITER_NEW_LABEL", 
    "CONDITIONS_ORGROUP", 
    "CONDITIONS_SERIES_LABEL_ADD", 
    "CONDITIONS_SERIES_LABEL_MAIN", 
    "CONDITIONS_UNLIMITED_LABEL_ADD", 
    "CONDITIONS_UNLIMITED_LABEL_MAIN", 
    "DETAILEDVIEW_COMPLETEBTNLABEL", 
    "DETAILEDVIEW_CONDITIONLABEL", 
    "DETAILEDVIEW_CONDITIONSFULLYLABEL", 
    "DETAILEDVIEW_CONDITIONSLABEL", 
    "DETAILEDVIEW_DISCARDBTNLABEL", 
    "DETAILEDVIEW_INFOPANEL_HEADER", 
    "DETAILEDVIEW_ORCONDITION", 
    "DETAILEDVIEW_RECRUITBTNLABEL", 
    "DETAILEDVIEW_RETRYBTNLABEL", 
    "DETAILEDVIEW_STARTBTNLABEL", 
    "DETAILEDVIEW_STATUS_COMPLETED", 
    "DETAILEDVIEW_STATUS_FULLYCOMPLETED", 
    "DETAILEDVIEW_STATUS_INPROGRESS", 
    "DETAILEDVIEW_STATUS_NA", 
    "DETAILEDVIEW_STATUS_RETURNSHEET", 
    "DETAILEDVIEW_STATUS_SHEETUSED", 
    "DETAILEDVIEW_TOOLTIPS_ADDITIONALCONDITIONS", 
    "DETAILEDVIEW_TOOLTIPS_ADDITIONALCONDITIONS_BODY", 
    "DETAILEDVIEW_TOOLTIPS_ADDITIONALCONDITIONS_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_COMMONCONDITIONS", 
    "DETAILEDVIEW_TOOLTIPS_COMMONCONDITIONS_BODY", 
    "DETAILEDVIEW_TOOLTIPS_COMMONCONDITIONS_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_DISCARDBTN", 
    "DETAILEDVIEW_TOOLTIPS_DISCARDBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_DISCARDBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_DISABLED", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_DISABLED_BODY", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_DISABLED_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_LOCKED", 
    "DETAILEDVIEW_TOOLTIPS_RECRUITBTN", 
    "DETAILEDVIEW_TOOLTIPS_RECRUITBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_RECRUITBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_RETRYBTN", 
    "DETAILEDVIEW_TOOLTIPS_RETRYBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_RETRYBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_RETURNAWARDLISTBTN", 
    "DETAILEDVIEW_TOOLTIPS_RETURNAWARDLISTBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_RETURNAWARDLISTBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_STARTBTN", 
    "DETAILEDVIEW_TOOLTIPS_STARTBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_STARTBTN_HEADER", 
    "FOURFREESHEETSOBTAINEDPOPUP_BUTTON", 
    "FOURFREESHEETSOBTAINEDPOPUP_HEADER", 
    "FOURFREESHEETSOBTAINEDPOPUP_PM2_DESCR", 
    "FOURFREESHEETSOBTAINEDPOPUP_PM2_PAWNEDDESCR", 
    "FOURFREESHEETSOBTAINEDPOPUP_REGULAR_DESCR", 
    "FOURFREESHEETSOBTAINEDPOPUP_REGULAR_PAWNEDDESCR", 
    "FREESHEETOBTAINEDPOPUP_PM2_DESCRLEFT", 
    "FREESHEETOBTAINEDPOPUP_PM2_DESCRRIGHT", 
    "FREESHEETOBTAINEDPOPUP_PM2_TITLE", 
    "FREESHEETOBTAINEDPOPUP_PM2_TITLELEFT", 
    "FREESHEETOBTAINEDPOPUP_PM2_TITLERIGHT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_DESCRLEFT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_DESCRRIGHT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_TITLE", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_TITLELEFT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_TITLERIGHT", 
    "FREESHEETPOPOVER_FREESHEETSINFO_DESCR", 
    "FREESHEETPOPOVER_FREESHEETSINFO_TITLE", 
    "FREESHEETPOPOVER_PAWNEDSHEETSINFO_DESCR", 
    "FREESHEETPOPOVER_PAWNEDSHEETSINFO_DESCR_NOONE", 
    "FREESHEETPOPOVER_PAWNEDSHEETSINFO_TITLE", 
    "FREESHEETPOPOVER_TITLE", 
    "HEADER_BACKBTN_DESCRLABEL_CAMPAIGN", 
    "HEADER_BACKBTN_DESCRLABEL_HANGAR", 
    "HEADER_BACKBTN_DESCRLABEL_OPERATION", 
    "HEADER_BACKBTN_LABEL", 
    "NAVIGATION_BACKBUTTON_ASSEMBLING", 
    "NAVIGATION_BACKBUTTON_CAMPAIGNSELECTOR", 
    "NAVIGATION_BACKBUTTON_DASHBOARD", 
    "NAVIGATION_BACKBUTTON_MISSIONS", 
    "NAVIGATION_BACKBUTTON_REWARDS", 
    "OPERATIONINFO_AWARDSBUTTON_LABEL", 
    "OPERATIONINFO_CHAINVEHREQ", 
    "OPERATIONINFO_LABEL", 
    "OPERATIONINFO_OPERATIONBTN_POSTPONED_DAYS", 
    "OPERATIONINFO_OPERATIONBTN_POSTPONED_LESSTHANDAY", 
    "OPERATIONINFO_TITLE", 
    "OPERATIONS_COMPLETED_DESC", 
    "OPERATIONS_CURRENT_DESC", 
    "OPERATIONS_FULLYCOMPLETED_DESC", 
    "OPERATIONS_LOCKED_DESC", 
    "OPERATIONS_TITLE1", 
    "OPERATIONS_TITLE10", 
    "OPERATIONS_TITLE11", 
    "OPERATIONS_TITLE2", 
    "OPERATIONS_TITLE3", 
    "OPERATIONS_TITLE4", 
    "OPERATIONS_TITLE5", 
    "OPERATIONS_TITLE6", 
    "OPERATIONS_TITLE7", 
    "OPERATIONS_TITLE8", 
    "OPERATIONS_TITLE9", 
    "OPERATIONS_UNLOCKED_DESC", 
    "OPERATIONTITLE_LABEL_DONE", 
    "OPERATIONTITLE_LABEL_EXCELLENTDONE", 
    "OPERATIONTITLE_LABEL_INPROGRESS_PM2", 
    "OPERATIONTITLE_LABEL_INPROGRESS_REGULAR", 
    "OPERATIONTITLE_LABEL_LOCKED", 
    "OPERATIONTITLE_LABEL_NOTSTARTED", 
    "OPERATIONTITLE_LABEL_NOTSTARTEDNOVEHICLE", 
    "OPERATIONTITLE_LABEL_NOVEHICLE_PM2", 
    "OPERATIONTITLE_LABEL_NOVEHICLE_REGULAR", 
    "OPERATIONTITLE_LABEL_TOMASTER", 
    "OPERATIONTITLE_LABEL_UNLOCKED_PM2", 
    "OPERATIONTITLE_LABEL_UNLOCKED_REGULAR", 
    "OPERATIONTITLE_TITLE", 
    "OPERATIONUNLOCKEDWINDOW_AWARDTEXT", 
    "OPERATIONUNLOCKEDWINDOW_DESCR", 
    "OPERATIONUNLOCKEDWINDOW_HEADER", 
    "OPERATIONUNLOCKEDWINDOW_NEXTBUTTON", 
    "OPERATIONUNLOCKEDWINDOW_TITLE", 
    "PAGES_BUTTON_INFOPAGE_DESCRIPTION", 
    "PAGES_BUTTON_VIDEO_DESCRIPTION", 
    "PERSONALMISSIONAWARDVIEW_AWARD_FREESHEET", 
    "PERSONALMISSIONAWARDVIEW_BOTTOMTABS_AWARDS_ADDITIONALAWARDS", 
    "PERSONALMISSIONAWARDVIEW_BOTTOMTABS_AWARDS_MAINAWARDS", 
    "PERSONALMISSIONAWARDVIEW_SUBTITLE", 
    "PERSONALMISSIONAWARDVIEW_TITLE", 
    "PERSONALMISSIONAWARDVIEW_TITLE_ONE", 
    "PERSONALMISSIONAWARDVIEW_TITLE_PERFECT", 
    "PERSONALMISSIONFIRSTENTRYVIEW_ACKNOWLEDGEBTN", 
    "PERSONALMISSIONFIRSTENTRYVIEW_DETAILEDDESCRIPTION_BTNBACK", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTCHASSIS", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTENGINE", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTGUN", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTHULL", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTHULLANDTURRET", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_CHASSIS", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_ENGINE", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_GUN", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_HULL", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_HULLANDTURRET", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_RADIO", 
    "PERSONALMISSIONS_TANKGIRLSPOPOVER_RECRUITBTN", 
    "PERSONALMISSIONS_TANKGIRLSPOPOVER_TITLE", 
    "PERSONALMISSIONS_VIDEO_TITLE", 
    "QUESTAWARDSCREEN_CONTINUEBTN_LABEL", 
    "QUESTAWARDSCREEN_NEXTQUESTBTN_LABEL", 
    "QUESTAWARDSCREEN_NEXTQUEST_TITLE_QUESTACCEPT", 
    "QUESTAWARDSCREEN_NEXTQUEST_TITLE_QUESTIMPROVE", 
    "QUESTAWARDSCREEN_OKBTN_LABEL", 
    "QUESTAWARDSCREEN_OPERATION", 
    "QUESTAWARDSCREEN_QUEST", 
    "QUESTAWARDSCREEN_RECRUITBTN_LABEL", 
    "QUESTPROGRESSTRACKING_STATUS_ONPAUSE", 
    "QUESTPROGRESSTRACKING_TRACKINGSTATUS", 
    "QUESTSTATUS_TANKCONDITION", 
    "SIDEBAR_COMPLETED", 
    "SIDEBAR_FULLCOMPLETED", 
    "SIDEBAR_NOTSELECTED", 
    "SIDEBAR_VEHICLES_AT_SPG", 
    "SIDEBAR_VEHICLES_ENUM", 
    "SIDEBAR_VEHICLES_HEAVYTANK", 
    "SIDEBAR_VEHICLES_LIGHTTANK", 
    "SIDEBAR_VEHICLES_MEDIUMTANK", 
    "SIDEBAR_VEHICLES_SPG", 
    "STATUSPANEL_FREESHEETBTN_LABEL", 
    "STATUSPANEL_FREESHEETS", 
    "STATUSPANEL_PAWNEDSHEETS", 
    "STATUSPANEL_PROCEEDEXECUTION_LABEL", 
    "STATUSPANEL_RESUMECOMPAING_LABEL", 
    "STATUSPANEL_STATUS_ALLDONE", 
    "STATUSPANEL_STATUS_ALLEXCELLENTDONE", 
    "STATUSPANEL_STATUS_FREESHEET", 
    "STATUSPANEL_STATUS_IMPROVE", 
    "STATUSPANEL_STATUS_LOCKED", 
    "STATUSPANEL_STATUS_PAWNED", 
    "STATUSPANEL_STATUS_SELECTTASK", 
    "STATUSPANEL_STATUS_SUSPENDED", 
    "TANKMODULETOOLTIPDATA_ALLIANCE_HELP_BODY", 
    "TANKMODULETOOLTIPDATA_ALLIANCE_INFO", 
    "TANKMODULETOOLTIPDATA_HELP_BODY", 
    "TANKMODULETOOLTIPDATA_HELP_TITLE", 
    "TANKMODULETOOLTIPDATA_INFO", 
    "TANKMODULETOOLTIPDATA_STATUS_ALLIANCE_NOTOBTAINED", 
    "TANKMODULETOOLTIPDATA_STATUS_ALLIANCE_OBTAINED", 
    "TANKMODULETOOLTIPDATA_STATUS_AVAILABLE", 
    "TANKMODULETOOLTIPDATA_STATUS_NOTOBTAINED", 
    "TANKMODULETOOLTIPDATA_STATUS_OBTAINED", 
    "TANKWOMANTOOLTIPDATA_ADVANTAGES_BROTHERHOOD", 
    "TANKWOMANTOOLTIPDATA_ADVANTAGES_NEWPERK", 
    "TANKWOMANTOOLTIPDATA_ADVANTAGES_TITLE", 
    "TANKWOMANTOOLTIPDATA_DESC_BODY", 
    "TANKWOMANTOOLTIPDATA_DESC_TITLE", 
    "TANKWOMANTOOLTIPDATA_SUBTITLE", 
    "TANKWOMANTOOLTIPDATA_TITLE", 
    "TASKDETAILSVIEW_ADDITIONALCONDITIONS", 
    "TASKDETAILSVIEW_BTNLABEL_RETURNAWARDSHEET", 
    "TASKDETAILSVIEW_BTNLABEL_RETURNAWARDSHEETS", 
    "TASKDETAILSVIEW_MAINCONDITIONS", 
    "USEAWARDSHEETWINDOW_ALL_NOVEHICLE_ENUM", 
    "USEAWARDSHEETWINDOW_CANCELBTN", 
    "USEAWARDSHEETWINDOW_INFO", 
    "USEAWARDSHEETWINDOW_LOCKED", 
    "USEAWARDSHEETWINDOW_NEEDAMOUNT", 
    "USEAWARDSHEETWINDOW_PM2_NOVEHICLE", 
    "USEAWARDSHEETWINDOW_REGULAR_NOVEHICLE", 
    "USEAWARDSHEETWINDOW_SHEETSTOTAL", 
    "USEAWARDSHEETWINDOW_SUBMITBTN", 
    "USEAWARDSHEETWINDOW_TITLE", 
    "chainNameByVehicleType", 
    "getAllianceChainTooltipDescr", 
    "getAllianceDetails", 
    "getAllianceName", 
    "getMultiplierDescr", 
    "sheetNoVehicleWarning"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.PERSONAL_MISSIONS.chainNameByVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.PERSONAL_MISSIONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.PERSONAL_MISSIONS.getAllianceChainTooltipDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.PERSONAL_MISSIONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.PERSONAL_MISSIONS.getAllianceDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.PERSONAL_MISSIONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.PERSONAL_MISSIONS.getAllianceName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.PERSONAL_MISSIONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.PERSONAL_MISSIONS.getMultiplierDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.PERSONAL_MISSIONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.PERSONAL_MISSIONS.sheetNoVehicleWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mpType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.PERSONAL_MISSIONS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### gui.server_events.recruit_helper.QUESTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1730, 
  "attribute_names": [
    "ACTION_AUTO_BERTHSPRICES", 
    "ACTION_AUTO_CALENDAR", 
    "ACTION_AUTO_CHANGEROLECOST", 
    "ACTION_AUTO_CLANCREATIONCOST", 
    "ACTION_AUTO_CREDITSDROPSKILLSCOST", 
    "ACTION_AUTO_CREDITSTANKMANCOST", 
    "ACTION_AUTO_DROPSKILLS_MIXED", 
    "ACTION_AUTO_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_MIXED", 
    "ACTION_AUTO_EXCHANGERATE", 
    "ACTION_AUTO_FEMALEPASSPORTCHANGECOST", 
    "ACTION_AUTO_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_AUTO_FREEXPTOTMANXPRATE", 
    "ACTION_AUTO_GOLDDROPSKILLSCOST", 
    "ACTION_AUTO_GOLDTANKMANCOST", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICE", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICEALL", 
    "ACTION_AUTO_MUL_GOODIEPRICE", 
    "ACTION_AUTO_MUL_GOODIEPRICEALL", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICE", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_AUTO_MUL_SHELLPRICE", 
    "ACTION_AUTO_MUL_SHELLPRICEALL", 
    "ACTION_AUTO_PAIDREMOVALCOST", 
    "ACTION_AUTO_PASSPORTCHANGECOST", 
    "ACTION_AUTO_PREMIUMPACKET14COST", 
    "ACTION_AUTO_PREMIUMPACKET180COST", 
    "ACTION_AUTO_PREMIUMPACKET1COST", 
    "ACTION_AUTO_PREMIUMPACKET30COST", 
    "ACTION_AUTO_PREMIUMPACKET360COST", 
    "ACTION_AUTO_PREMIUMPACKET3COST", 
    "ACTION_AUTO_PREMIUMPACKET7COST", 
    "ACTION_AUTO_PREMIUMPACKET90COST", 
    "ACTION_AUTO_SET_EQUIPMENTPRICE", 
    "ACTION_AUTO_SET_GOODIEPRICE", 
    "ACTION_AUTO_SET_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_SET_PRICEGROUPPRICE", 
    "ACTION_AUTO_SET_SHELLPRICE", 
    "ACTION_AUTO_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_MIXED", 
    "ACTION_AUTO_SLOTSPRICES", 
    "ACTION_AUTO_TANKMEN_MIXED", 
    "ACTION_AUTO_TRADEINSELLPRICEFACTOR", 
    "ACTION_AUTO_VEHICLEBUYPRICE", 
    "ACTION_AUTO_VEHICLERENTPRICE", 
    "ACTION_AUTO_WINXPFACTORMODE_ALWAYS", 
    "ACTION_AUTO_WINXPFACTORMODE_DAILY", 
    "ACTION_BOOSTER_BOOSTER_CREDITS", 
    "ACTION_BOOSTER_BOOSTER_CREW_XP", 
    "ACTION_BOOSTER_BOOSTER_FREE_XP", 
    "ACTION_BOOSTER_BOOSTER_REPAIR", 
    "ACTION_BOOSTER_BOOSTER_XP", 
    "ACTION_BUTTON_BERTHSPRICES", 
    "ACTION_BUTTON_CALENDAR", 
    "ACTION_BUTTON_CHANGEROLECOST", 
    "ACTION_BUTTON_CLANCREATIONCOST", 
    "ACTION_BUTTON_CREDITSDROPSKILLSCOST", 
    "ACTION_BUTTON_CREDITSTANKMANCOST", 
    "ACTION_BUTTON_DROPSKILLS_MIXED", 
    "ACTION_BUTTON_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_MIXED", 
    "ACTION_BUTTON_EXCHANGERATE", 
    "ACTION_BUTTON_FEMALEPASSPORTCHANGECOST", 
    "ACTION_BUTTON_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_BUTTON_FREEXPTOTMANXPRATE", 
    "ACTION_BUTTON_GOLDDROPSKILLSCOST", 
    "ACTION_BUTTON_GOLDTANKMANCOST", 
    "ACTION_BUTTON_MUL_EQUIPMENTPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICEALL", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICE", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_BUTTON_MUL_SHELLPRICE", 
    "ACTION_BUTTON_PAIDREMOVALCOST", 
    "ACTION_BUTTON_PASSPORTCHANGECOST", 
    "ACTION_BUTTON_PREMIUMPACKET_CONTINUE", 
    "ACTION_BUTTON_PREMIUMPACKET_NEW", 
    "ACTION_BUTTON_SET_EQUIPMENTPRICE", 
    "ACTION_BUTTON_SET_GOODIEPRICE", 
    "ACTION_BUTTON_SET_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_SET_PRICEGROUPPRICE", 
    "ACTION_BUTTON_SET_SHELLPRICE", 
    "ACTION_BUTTON_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_MIXED", 
    "ACTION_BUTTON_SLOTSPRICES", 
    "ACTION_BUTTON_TANKMEN_MIXED", 
    "ACTION_BUTTON_TRADEINSELLPRICEFACTOR", 
    "ACTION_BUTTON_VEHICLEBUYPRICE", 
    "ACTION_BUTTON_VEHICLERENTPRICE", 
    "ACTION_BUTTON_WINXPFACTORMODE_ALWAYS", 
    "ACTION_BUTTON_WINXPFACTORMODE_DAILY", 
    "ACTION_CHAIN_HINT_CAMOUFLAGES", 
    "ACTION_CHAIN_HINT_CHANGEDOCUMENTS", 
    "ACTION_CHAIN_HINT_CHANGEROLEDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETRAINING", 
    "ACTION_CHAIN_HINT_CUSTOMIZATION", 
    "ACTION_CHAIN_HINT_DROPSKILLS", 
    "ACTION_CHAIN_HINT_EMBLEMS", 
    "ACTION_CHAIN_HINT_INSCRIPTIONS", 
    "ACTION_CHAIN_HINT_OPENCREWBOOKS", 
    "ACTION_CHAIN_HINT_OPENPERSONALCASE", 
    "ACTION_CHAIN_HINT_PREMDAYS", 
    "ACTION_CHAIN_HINT_REMOVALCOST", 
    "ACTION_CHAIN_HINT_RETRAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_SHELLSPRICE", 
    "ACTION_CHAIN_HINT_WINXPFACTORMODE", 
    "ACTION_COMINGSOON_LABEL", 
    "ACTION_COMINGSOON_TIME", 
    "ACTION_DISCOUNT_DISCOUNTTEXT", 
    "ACTION_DISCOUNT_DISCOUNTUPTOTEXT", 
    "ACTION_DISCOUNT_MODIFIER", 
    "ACTION_DISCOUNT_MORE", 
    "ACTION_DISCOUNT_PERCENT", 
    "ACTION_DISCOUNT_TRADEINLABELTEXT", 
    "ACTION_DISCOUNT_XP", 
    "ACTION_EMPTY_BTNLABEL", 
    "ACTION_EMPTY_INFO", 
    "ACTION_ENUM", 
    "ACTION_EXCHANGERATE_GOLD2CREDIT", 
    "ACTION_FULL_BERTHSPRICES", 
    "ACTION_FULL_CALENDAR", 
    "ACTION_FULL_CHANGEROLECOST", 
    "ACTION_FULL_CLANCREATIONCOST", 
    "ACTION_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_FULL_CREDITSTANKMANCOST", 
    "ACTION_FULL_DROPSKILLS_MIXED", 
    "ACTION_FULL_EXCHANGERATE", 
    "ACTION_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_FULL_GOLDTANKMANCOST", 
    "ACTION_FULL_MUL_SHELLPRICE", 
    "ACTION_FULL_PAIDREMOVALCOST", 
    "ACTION_FULL_PASSPORTCHANGECOST", 
    "ACTION_FULL_PREMIUMPACKET14COST", 
    "ACTION_FULL_PREMIUMPACKET180COST", 
    "ACTION_FULL_PREMIUMPACKET1COST", 
    "ACTION_FULL_PREMIUMPACKET30COST", 
    "ACTION_FULL_PREMIUMPACKET360COST", 
    "ACTION_FULL_PREMIUMPACKET3COST", 
    "ACTION_FULL_PREMIUMPACKET7COST", 
    "ACTION_FULL_PREMIUMPACKET90COST", 
    "ACTION_FULL_SET_SHELLPRICE", 
    "ACTION_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_MIXED", 
    "ACTION_FULL_SLOTSPRICES", 
    "ACTION_FULL_TANKMEN_MIXED", 
    "ACTION_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_FULL_VEHICLEBUYPRICE", 
    "ACTION_FULL_VEHICLERENTPRICE", 
    "ACTION_FULL_WINXPFACTORMODE_ALWAYS", 
    "ACTION_FULL_WINXPFACTORMODE_DAILY", 
    "ACTION_HERO_FULL_BERTHSPRICES", 
    "ACTION_HERO_FULL_CALENDAR", 
    "ACTION_HERO_FULL_CHANGEROLECOST", 
    "ACTION_HERO_FULL_CLANCREATIONCOST", 
    "ACTION_HERO_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_HERO_FULL_DROPSKILLS_MIXED", 
    "ACTION_HERO_FULL_EXCHANGERATE", 
    "ACTION_HERO_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_HERO_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_HERO_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_HERO_FULL_MUL_SHELLPRICE", 
    "ACTION_HERO_FULL_PAIDREMOVALCOST", 
    "ACTION_HERO_FULL_PASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_PREMIUMPACKET14COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET180COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET1COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET30COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET360COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET3COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET7COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET90COST", 
    "ACTION_HERO_FULL_SET_SHELLPRICE", 
    "ACTION_HERO_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_MIXED", 
    "ACTION_HERO_FULL_SLOTSPRICES", 
    "ACTION_HERO_FULL_TANKMEN_MIXED", 
    "ACTION_HERO_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_LABEL_BATTLEQUESTS", 
    "ACTION_MORE_TYPE_CUSTOMIZATIONS", 
    "ACTION_MORE_TYPE_EQUIPMENT", 
    "ACTION_MORE_TYPE_GOODIES", 
    "ACTION_MORE_TYPE_OPTIONALDEVICES", 
    "ACTION_MORE_TYPE_VEHICLES", 
    "ACTION_SHORT_BERTHSPRICES", 
    "ACTION_SHORT_CHANGEROLECOST", 
    "ACTION_SHORT_CLANCREATIONCOST", 
    "ACTION_SHORT_CREDITSDROPSKILLSCOST", 
    "ACTION_SHORT_CREDITSTANKMANCOST", 
    "ACTION_SHORT_DROPSKILLS_MIXED", 
    "ACTION_SHORT_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_SHORT_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_SHORT_EQUIPMENT_MIXED", 
    "ACTION_SHORT_EXCHANGERATE", 
    "ACTION_SHORT_FEMALEPASSPORTCHANGECOST", 
    "ACTION_SHORT_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_SHORT_FREEXPTOTMANXPRATE", 
    "ACTION_SHORT_GOLDDROPSKILLSCOST", 
    "ACTION_SHORT_GOLDTANKMANCOST", 
    "ACTION_SHORT_MUL_EQUIPMENTPRICE", 
    "ACTION_SHORT_MUL_GOODIEPRICE", 
    "ACTION_SHORT_MUL_GOODIEPRICEALL", 
    "ACTION_SHORT_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_SHORT_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_SHORT_MUL_PRICEGROUPPRICE", 
    "ACTION_SHORT_MUL_PRICEGROUPPRICEALL", 
    "ACTION_SHORT_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_SHORT_MUL_SHELLPRICE", 
    "ACTION_SHORT_PAIDREMOVALCOST", 
    "ACTION_SHORT_PASSPORTCHANGECOST", 
    "ACTION_SHORT_PREMIUMPACKET14COST", 
    "ACTION_SHORT_PREMIUMPACKET180COST", 
    "ACTION_SHORT_PREMIUMPACKET1COST", 
    "ACTION_SHORT_PREMIUMPACKET30COST", 
    "ACTION_SHORT_PREMIUMPACKET360COST", 
    "ACTION_SHORT_PREMIUMPACKET3COST", 
    "ACTION_SHORT_PREMIUMPACKET7COST", 
    "ACTION_SHORT_PREMIUMPACKET90COST", 
    "ACTION_SHORT_SET_EQUIPMENTPRICE", 
    "ACTION_SHORT_SET_GOODIEPRICE", 
    "ACTION_SHORT_SET_OPTIONALDEVICEPRICE", 
    "ACTION_SHORT_SET_PRICEGROUPPRICE", 
    "ACTION_SHORT_SET_SHELLPRICE", 
    "ACTION_SHORT_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_SHORT_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_SHORT_SHELL_MIXED", 
    "ACTION_SHORT_SLOTSPRICES", 
    "ACTION_SHORT_TANKMEN_MIXED", 
    "ACTION_SHORT_TRADEINSELLPRICEFACTOR", 
    "ACTION_SHORT_VEHICLEBUYPRICE_MORE", 
    "ACTION_SHORT_VEHICLEBUYPRICE_ONE", 
    "ACTION_SHORT_VEHICLEBUYPRICE_TWO", 
    "ACTION_SHORT_VEHICLERENTPRICE_MORE", 
    "ACTION_SHORT_VEHICLERENTPRICE_ONE", 
    "ACTION_SHORT_VEHICLERENTPRICE_TWO", 
    "ACTION_SHORT_WINXPFACTORMODE_ALWAYS", 
    "ACTION_SHORT_WINXPFACTORMODE_DAILY", 
    "ACTION_TIME_FINISH", 
    "ACTION_TIME_LEFT", 
    "BATTLECONDITION_TASK_STATUS_DONE", 
    "BATTLECONDITION_TASK_STATUS_FAILED", 
    "BATTLEPROGRESS_AFTERBATTLERESULT", 
    "BATTLEPROGRESS_ALERTLABEL_REPAIRMODULES", 
    "BATTLEPROGRESS_ALERTLABEL_TITLE", 
    "BATTLEPROGRESS_DAMAGELEFT", 
    "BATTLEPROGRESS_KILLSLEFT", 
    "BATTLEPROGRESS_LIMITEDBYTIME", 
    "BATTLEPROGRESS_POSITION_ADVANTAGE", 
    "BATTLEPROGRESS_POSITION_LEFT", 
    "BATTLEPROGRESS_POSITION_SHORT", 
    "BONUSES_BOOSTERS_NAME", 
    "BONUSES_BPCOIN_DESCRIPTION", 
    "BONUSES_BPTALER_DESCRIPTION", 
    "BONUSES_COMPENSATION", 
    "BONUSES_COMPENSATION_BODY", 
    "BONUSES_COMPENSATION_HEADER", 
    "BONUSES_CREDITS_DESCRIPTION", 
    "BONUSES_CREWBOOK_TEXT", 
    "BONUSES_CREWSKIN_TEXT", 
    "BONUSES_CRYSTAL_DESCRIPTION", 
    "BONUSES_CUSTOMIZATION_VALUE", 
    "BONUSES_DISCOUNT_NAME", 
    "BONUSES_DOSSIER_ACHIVE", 
    "BONUSES_DOSSIER_BADGE", 
    "BONUSES_EQUIPCOIN_DESCRIPTION", 
    "BONUSES_EVENTCOIN_DESCRIPTION", 
    "BONUSES_FREEXPPERSONALRATE", 
    "BONUSES_FREEXP_DESCRIPTION", 
    "BONUSES_GOLDPERSONALRATE", 
    "BONUSES_GOLD_DESCRIPTION", 
    "BONUSES_ITEMS_NAME", 
    "BONUSES_ITEM_ADDITIONBONUS", 
    "BONUSES_ITEM_BERTHS", 
    "BONUSES_ITEM_CREDITSFACTOR", 
    "BONUSES_ITEM_CREWSKIN", 
    "BONUSES_ITEM_FREEXPFACTOR", 
    "BONUSES_ITEM_PREMIUM", 
    "BONUSES_ITEM_PREMIUMPLUS", 
    "BONUSES_ITEM_SLOTS", 
    "BONUSES_ITEM_TANKMAN", 
    "BONUSES_ITEM_TANKMENXP", 
    "BONUSES_ITEM_TANKMENXPFACTOR", 
    "BONUSES_ITEM_TANKMEN_NO_SKILLS", 
    "BONUSES_ITEM_TANKMEN_WITH_SKILLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.QUESTS.getActionDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.QUESTS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.QUESTS.getAddBottomVehType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, alliance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.QUESTS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.QUESTS.getBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.QUESTS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.QUESTS.getDetailsDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleTypeName, keyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.QUESTS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.QUESTS.getTokenTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.QUESTS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.RECRUITS_NOTIFICATIONS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

recruitsNotifications

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Social Features and Communication

### gui.server_events.recruit_helper.RecruitGroupID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "WOMEN1"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.RecruitSourceID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 63, 
  "attribute_names": [
    "BUFFON", 
    "COMMANDER_MARINA", 
    "COMMANDER_PATRICK", 
    "EVENTS", 
    "LOOTBOX", 
    "TANKWOMAN", 
    "TWITCH_0", 
    "TWITCH_1", 
    "TWITCH_10", 
    "TWITCH_11", 
    "TWITCH_12", 
    "TWITCH_13", 
    "TWITCH_14", 
    "TWITCH_15", 
    "TWITCH_16", 
    "TWITCH_17", 
    "TWITCH_18", 
    "TWITCH_19", 
    "TWITCH_2", 
    "TWITCH_20", 
    "TWITCH_21", 
    "TWITCH_22", 
    "TWITCH_23", 
    "TWITCH_24", 
    "TWITCH_25", 
    "TWITCH_26", 
    "TWITCH_27", 
    "TWITCH_28", 
    "TWITCH_29", 
    "TWITCH_3", 
    "TWITCH_30", 
    "TWITCH_31", 
    "TWITCH_32", 
    "TWITCH_33", 
    "TWITCH_34", 
    "TWITCH_35", 
    "TWITCH_36", 
    "TWITCH_37", 
    "TWITCH_38", 
    "TWITCH_39", 
    "TWITCH_4", 
    "TWITCH_40", 
    "TWITCH_41", 
    "TWITCH_42", 
    "TWITCH_43", 
    "TWITCH_44", 
    "TWITCH_45", 
    "TWITCH_46", 
    "TWITCH_47", 
    "TWITCH_48", 
    "TWITCH_49", 
    "TWITCH_5", 
    "TWITCH_50", 
    "TWITCH_6", 
    "TWITCH_7", 
    "TWITCH_8", 
    "TWITCH_9", 
    "TWITCH_GIRL", 
    "TWITCH_GUY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Logging and Diagnostics

### gui.server_events.recruit_helper.TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "ANONYMIZER_TEAMSTATS_BODY", 
    "ANONYMIZER_TEAMSTATS_HEADER", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_ATTENTION", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_BODY", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_HEADER", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_ATTENTION", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_BODY", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_HEADER", 
    "AWARDITEM_ABILITYTOKEN_BODY", 
    "AWARDITEM_ABILITYTOKEN_HEADER", 
    "AWARDITEM_ADDITIONAL_BONUSES_BODY", 
    "AWARDITEM_ADDITIONAL_BONUSES_HEADER", 
    "AWARDITEM_ALL_BODY_ENUM", 
    "AWARDITEM_ALL_HEADER_ENUM", 
    "AWARDITEM_ATTENDANCE_REWARD_BODY", 
    "AWARDITEM_ATTENDANCE_REWARD_HEADER", 
    "AWARDITEM_BADGES_BODY", 
    "AWARDITEM_BADGES_HEADER", 
    "AWARDITEM_BATTLETOKEN_DESCRIPTION", 
    "AWARDITEM_BATTLETOKEN_ONE_BODY", 
    "AWARDITEM_BATTLETOKEN_ONE_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_BODY", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_LINE", 
    "AWARDITEM_BATTLE_BONUSES_BODY", 
    "AWARDITEM_BATTLE_BONUSES_HEADER", 
    "AWARDITEM_BERTHS_BODY", 
    "AWARDITEM_BERTHS_HEADER", 
    "AWARDITEM_BPCOIN", 
    "AWARDITEM_BPCOIN_BODY", 
    "AWARDITEM_BPCOIN_HEADER", 
    "AWARDITEM_BPTALER_BODY", 
    "AWARDITEM_BPTALER_HEADER", 
    "AWARDITEM_BRCOIN_BODY", 
    "AWARDITEM_BRCOIN_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_HEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.server_events.recruit_helper.TankmanDescr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 93, 
  "attribute_names": [
    "_TankmanDescr__findAffordableLevel", 
    "_TankmanDescr__initBonusSkillLevels", 
    "_TankmanDescr__initFromCompactDescr", 
    "_TankmanDescr__levelUpLastSkill", 
    "_TankmanDescr__paramsOnVehicle", 
    "_TankmanDescr__readSkills", 
    "_updateRank", 
    "addSkill", 
    "addXP", 
    "bonusSkills", 
    "bonusSkillsLevels", 
    "checkCrewRestrictionsByVehicleTags", 
    "checkRestrictionsByVehicleTags", 
    "checkSkillsRestrictionsByVehicleTags", 
    "dropIrrelevantSkills", 
    "dropSkill", 
    "dropSkills", 
    "earnedSkills", 
    "earnedSkillsCount", 
    "freeSkills", 
    "freeXP", 
    "getActiveBonusSkills", 
    "getActiveSkills", 
    "getActiveSkillsMask", 
    "getBattleXpGainFactor", 
    "getBonusSkillsForRole", 
    "getFullSkillsCount", 
    "getNewBonusSkillsCount", 
    "getNewSkillsCount", 
    "getPassport", 
    "getPossibleBonusSkills", 
    "getResidualXpForNextSkillLevel", 
    "getRestrictions", 
    "getRoleBonusSkills", 
    "getSkillLevelFromXp", 
    "getSkillsCountFromXp", 
    "getSkillsMask", 
    "getTotalSkillsProgress", 
    "getTotalSkillsProgressPercent", 
    "getXpCostForSkillsLevels", 
    "gid", 
    "group", 
    "hasMaxEfficiency", 
    "hasSkills", 
    "irrelevantSkills", 
    "isFreeDropSkills", 
    "isFreeSkillCompletionRequiped", 
    "isMaxSkillXp", 
    "isMaxedXp", 
    "isOwnVehicleOrPremium", 
    "isRestorable", 
    "isUnique", 
    "kpi", 
    "lastSkillLevel", 
    "lastSkillNumber", 
    "lastSkillSeqNumber", 
    "levelUpXpCost", 
    "makeCompactDescr", 
    "maxSkillsCount", 
    "nativeRoles", 
    "needEfficiencyXP", 
    "needXpForMaxSkills", 
    "needXpForVeteran", 
    "newFreeSkillsCount", 
    "replaceFreeSkill", 
    "replacePassport", 
    "respecialize", 
    "roleID", 
    "roleLevel", 
    "selectedBonusSkillsCount", 
    "selectedFreeSkills", 
    "selectedFreeSkillsCount", 
    "selectedSkills", 
    "selectedSkillsCount", 
    "skillLevel", 
    "skillLevels", 
    "skillUpXpCost", 
    "skills", 
    "skillsEfficiency", 
    "totalBonusSkills", 
    "totalMajorSkills", 
    "totalXP", 
    "truncateXP", 
    "validatePassport", 
    "validateSkill", 
    "validateSkillEquipment", 
    "validateSkillUtilization", 
    "vehicleTypeCompDescr"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TankmanDescr._TankmanDescr__findAffordableLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentLevel, skillNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TankmanDescr._TankmanDescr__initBonusSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr._TankmanDescr__initFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, battleOnly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TankmanDescr._TankmanDescr__levelUpLastSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr._TankmanDescr__paramsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr._TankmanDescr__readSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cd, numSkills)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr._updateRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TankmanDescr.addSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.addXP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TankmanDescr.bonusSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.bonusSkillsLevels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.checkCrewRestrictionsByVehicleTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.server_events.recruit_helper.TankmanDescr.checkRestrictionsByVehicleTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, restrictionType, errorMessage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.checkSkillsRestrictionsByVehicleTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Vehicles, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.server_events.recruit_helper.TankmanDescr.dropIrrelevantSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.dropSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.dropSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.earnedSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.earnedSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.freeSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.freeXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TankmanDescr.getActiveBonusSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.getActiveSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.getActiveSkillsMask

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.getBattleXpGainFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType, commanderTutorXpBonusFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.getBonusSkillsForRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.getFullSkillsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.getNewBonusSkillsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.getNewSkillsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.getPassport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TankmanDescr.getPossibleBonusSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusRoles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.getResidualXpForNextSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.getRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TankmanDescr.getRoleBonusSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, activeRoles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.getSkillLevelFromXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (skillsNum, availableXp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.getSkillsCountFromXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (availableXp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.getSkillsMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.getTotalSkillsProgress

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.getTotalSkillsProgressPercent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.getXpCostForSkillsLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (lastSkillLevel, lastSkillSeqNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.gid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TankmanDescr.group

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TankmanDescr.hasMaxEfficiency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TankmanDescr.hasSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.irrelevantSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.isFreeDropSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.isFreeSkillCompletionRequiped

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, curUtilization)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.isMaxSkillXp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.isMaxedXp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TankmanDescr.isOwnVehicleOrPremium

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.isRestorable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TankmanDescr.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TankmanDescr.kpi

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TankmanDescr.lastSkillLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.lastSkillNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.lastSkillSeqNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.levelUpXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (fromSkillLevel, skillSeqNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TankmanDescr.makeCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TankmanDescr.maxSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.nativeRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TankmanDescr.needEfficiencyXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TankmanDescr.needXpForMaxSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.needXpForVeteran

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TankmanDescr.newFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.replaceFreeSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldSkillName, newSkillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.replacePassport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TankmanDescr.respecialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newVehicleTypeID, newSkillsEfficiency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TankmanDescr.roleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TankmanDescr.roleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TankmanDescr.selectedBonusSkillsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.selectedFreeSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.selectedFreeSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.selectedSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.selectedSkillsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.skillLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.skillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, activeRoles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.skillUpXpCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (lastSkillSeqNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.skills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.skillsEfficiency

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.totalBonusSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.totalMajorSkills

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.totalXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TankmanDescr.truncateXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper.TankmanDescr.validatePassport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, isFemale, fnGroupID, firstNameID, lnGroupID, lastNameID, iGroupID, iconID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Security and Validation

### gui.server_events.recruit_helper.TankmanDescr.validateSkill

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.validateSkillEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr, idxInCrew, equipment)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.validateSkillUtilization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.TankmanDescr.vehicleTypeCompDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BASE_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

base

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 63, 
  "attribute_names": [
    "_BaseRecruitInfo__makeFakeDescriptor", 
    "_crewCustomName", 
    "_expiryTime", 
    "_firstName", 
    "_freeSkills", 
    "_freeXP", 
    "_getCrewCustomName", 
    "_getDefaultNation", 
    "_getFreeSkillsForDescr", 
    "_getNationGroup", 
    "_getSkillsForDescr", 
    "_group", 
    "_hasNewSkill", 
    "_icon", 
    "_isFemale", 
    "_isPremium", 
    "_lastName", 
    "_lastSkillLevel", 
    "_learntSkills", 
    "_nations", 
    "_recruitID", 
    "_roleLevel", 
    "_roles", 
    "_sourceID", 
    "defaultNation", 
    "defaultRole", 
    "getAllKnownSkills", 
    "getBarracksIcon", 
    "getBigIcon", 
    "getCrewCustomName", 
    "getDescription", 
    "getDynIconName", 
    "getEarnedSkills", 
    "getEventName", 
    "getExpiryTime", 
    "getExpiryTimeStamp", 
    "getFakeTankman", 
    "getFakeTankmanInVehicle", 
    "getFirstName", 
    "getFreeSkills", 
    "getFreeXP", 
    "getFullUserName", 
    "getGroupName", 
    "getIsPremium", 
    "getLabel", 
    "getLastName", 
    "getLastSkillLevel", 
    "getNations", 
    "getNewSkillCount", 
    "getRankID", 
    "getRecruitID", 
    "getRoleLevel", 
    "getRoles", 
    "getSmallIcon", 
    "getSourceID", 
    "getSpecialIcon", 
    "getSpecialVoiceTag", 
    "isFemale"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo._getCrewCustomName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo._getDefaultNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo._getFreeSkillsForDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo._getNationGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo._getSkillsForDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo.defaultRole

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo.getBarracksIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo.getBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo.getCrewCustomName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo.getDynIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo.getEarnedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo.getEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo.getExpiryTimeStamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo.getFakeTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper._BaseRecruitInfo.getFakeTankmanInVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo.getFirstName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo.getFreeSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo.getFreeXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo.getFullUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo.getGroupName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo.getIsPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.server_events.recruit_helper._BaseRecruitInfo.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo.getLastName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo.getLastSkillLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo.getNations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo.getNewSkillCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo.getRankID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo.getRoleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo.getRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo.getSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo.getSourceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo.getSpecialVoiceTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, specialSoundCtrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._BaseRecruitInfo.isFemale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._INCREASE_LIMIT_LOGIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._NEW_SKILL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

new_skill

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._QuestRecruitInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_QuestRecruitInfo__operationName", 
    "_getFreeSkillsForDescr", 
    "getDescription", 
    "getEventName", 
    "getHowToGetInfo", 
    "getLabel", 
    "getNewSkillCount"
  ], 
  "bases": [
    "gui.server_events.recruit_helper._BaseRecruitInfo"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper._QuestRecruitInfo._getFreeSkillsForDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._QuestRecruitInfo"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._QuestRecruitInfo.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._QuestRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper._QuestRecruitInfo.getEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._QuestRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper._QuestRecruitInfo.getHowToGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._QuestRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper._QuestRecruitInfo.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._QuestRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper._QuestRecruitInfo.getNewSkillCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._QuestRecruitInfo"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._TANKMAN_ICON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tankman.png

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper._TANKMAN_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tankman

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper._TANKWOMAN_ICON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

girl-empty.png

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper._TANKWOMAN_ROLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper._TokenRecruitInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_TokenRecruitInfo__freeSkills", 
    "_TokenRecruitInfo__parseTankmanData", 
    "_getCrewCustomName", 
    "_getFreeSkillsForDescr", 
    "_getSkillsForDescr", 
    "getDescription", 
    "getEventName", 
    "getFullUserNameByNation", 
    "getHowToGetInfo", 
    "getIconByNation", 
    "getLabel"
  ], 
  "bases": [
    "gui.server_events.recruit_helper._BaseRecruitInfo"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._TokenRecruitInfo._TokenRecruitInfo__parseTankmanData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._TokenRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.server_events.recruit_helper._TokenRecruitInfo._getCrewCustomName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._TokenRecruitInfo"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._TokenRecruitInfo._getFreeSkillsForDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._TokenRecruitInfo"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._TokenRecruitInfo._getSkillsForDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._TokenRecruitInfo"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._TokenRecruitInfo.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._TokenRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._TokenRecruitInfo.getEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._TokenRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._TokenRecruitInfo.getFullUserNameByNation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._TokenRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._TokenRecruitInfo.getHowToGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._TokenRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._TokenRecruitInfo.getIconByNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._TokenRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._TokenRecruitInfo.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.server_events.recruit_helper._TokenRecruitInfo"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._getRecruitInfoFromQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper._getRecruitInfoFromToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.getAllRecruitsInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.getNewRecruits

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.getNewRecruitsCounter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.getRecruitIDs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.getRecruitInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (recruitID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.getSourceIdFromQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.getTankmanRewardQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.server_events.recruit_helper.removeRecruitForVisit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (recruitID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.replaceHyphenToUnderscore

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.setNewRecruitVisited

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (recruitID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.recruit_helper.updateNegative

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.server_events.recruit_helper.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.level (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.server_events.recruit_helper - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.server_events.recruit_helper - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.server_events.recruit_helper.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getGroups (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.IEventsCache.prefetcher (Runtime property descriptor)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.fini (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.IEventsCache.questsProgress (Runtime property descriptor)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getCompensation (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.IEventsCache.isStarted (Runtime property descriptor)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.start (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getQuests (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.IEventsCache.waitForSync (Runtime property descriptor)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.stop (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.init (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.clear (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getRentAction (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getEvents (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getActions (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.update (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getItemAction (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache - **DECLARES_METHOD** -> gui.server_events.recruit_helper.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.server_events.recruit_helper - **IMPORTS** -> gui.shared.gui_items.Tankman (Runtime module namespace reference)
- gui.server_events.recruit_helper._TokenRecruitInfo - **INHERITS** -> gui.server_events.recruit_helper._BaseRecruitInfo (Runtime class __bases__)
- gui.server_events.recruit_helper._TokenRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._TokenRecruitInfo.getHowToGetInfo (Runtime class dictionary)
- gui.server_events.recruit_helper._TokenRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._TokenRecruitInfo._getFreeSkillsForDescr (Runtime class dictionary)
- gui.server_events.recruit_helper._TokenRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._TokenRecruitInfo._getCrewCustomName (Runtime class dictionary)
- gui.server_events.recruit_helper._TokenRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._TokenRecruitInfo._TokenRecruitInfo__parseTankmanData (Runtime class dictionary)
- gui.server_events.recruit_helper._TokenRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._TokenRecruitInfo.getDescription (Runtime class dictionary)
- gui.server_events.recruit_helper._TokenRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._TokenRecruitInfo.getIconByNation (Runtime class dictionary)
- gui.server_events.recruit_helper._TokenRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._TokenRecruitInfo._getSkillsForDescr (Runtime class dictionary)
- gui.server_events.recruit_helper._TokenRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._TokenRecruitInfo.getLabel (Runtime class dictionary)
- gui.server_events.recruit_helper._TokenRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._TokenRecruitInfo.getEventName (Runtime class dictionary)
- gui.server_events.recruit_helper._TokenRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._TokenRecruitInfo.getFullUserNameByNation (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.isRestorable (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.lastSkillNumber (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.roleID (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.skillUpXpCost (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.getActiveSkills (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.skillLevel (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.isUnique (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.hasMaxEfficiency (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.replaceFreeSkill (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.nativeRoles (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.addSkill (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.replacePassport (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.getTotalSkillsProgress (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.getFullSkillsCount (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.irrelevantSkills (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr._TankmanDescr__initFromCompactDescr (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.dropIrrelevantSkills (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.group (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.needXpForMaxSkills (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.getPossibleBonusSkills (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.validateSkillUtilization (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.addXP (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.getRestrictions (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.lastSkillLevel (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.getRoleBonusSkills (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.getXpCostForSkillsLevels (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.isMaxSkillXp (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.freeXP (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.getBattleXpGainFactor (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.needEfficiencyXP (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.totalXP (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr._TankmanDescr__initBonusSkillLevels (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr._TankmanDescr__levelUpLastSkill (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.getBonusSkillsForRole (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.maxSkillsCount (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.freeSkills (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.selectedSkills (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.validatePassport (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.earnedSkillsCount (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.dropSkill (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.isFreeSkillCompletionRequiped (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.skills (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr._updateRank (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.getSkillLevelFromXp (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.checkSkillsRestrictionsByVehicleTags (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.kpi (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.isOwnVehicleOrPremium (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.roleLevel (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.getResidualXpForNextSkillLevel (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.selectedSkillsCount (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.needXpForVeteran (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.vehicleTypeCompDescr (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.validateSkillEquipment (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.hasSkills (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.isFreeDropSkills (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.checkRestrictionsByVehicleTags (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.bonusSkillsLevels (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.getTotalSkillsProgressPercent (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.getActiveSkillsMask (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.skillLevels (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.getSkillsMask (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.getSkillsCountFromXp (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.totalMajorSkills (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.getActiveBonusSkills (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.newFreeSkillsCount (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.selectedFreeSkillsCount (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.dropSkills (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.selectedBonusSkillsCount (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.truncateXP (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.isMaxedXp (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.getNewBonusSkillsCount (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.selectedFreeSkills (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr._TankmanDescr__findAffordableLevel (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.levelUpXpCost (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.bonusSkills (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.skillsEfficiency (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.respecialize (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.validateSkill (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr._TankmanDescr__readSkills (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.totalBonusSkills (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.checkCrewRestrictionsByVehicleTags (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.lastSkillSeqNumber (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.gid (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.makeCompactDescr (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.getPassport (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper.TankmanDescr.earnedSkills (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr.getNewSkillsCount (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr - **DECLARES_METHOD** -> gui.server_events.recruit_helper.TankmanDescr._TankmanDescr__paramsOnVehicle (Runtime class dictionary)
- gui.server_events.recruit_helper - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- gui.server_events.recruit_helper - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.server_events.recruit_helper.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.getNotifications (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.setManualData (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings._getValue (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.setCounters (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.getFavorites (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.clearCache (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.getCounters (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.setNotifications (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings._readSection (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings._readUserSection (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.getFilter (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.setSettings (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.rebindKey (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.convert (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.getSettings (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.setFavorites (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.setFilter (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.getManualData (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings._setValue (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings - **DECLARES_METHOD** -> gui.server_events.recruit_helper.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.server_events.recruit_helper.RecruitGroupID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.recruit_helper._QuestRecruitInfo - **INHERITS** -> gui.server_events.recruit_helper._BaseRecruitInfo (Runtime class __bases__)
- gui.server_events.recruit_helper._QuestRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._QuestRecruitInfo.getHowToGetInfo (Runtime class dictionary)
- gui.server_events.recruit_helper._QuestRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._QuestRecruitInfo._getFreeSkillsForDescr (Runtime class dictionary)
- gui.server_events.recruit_helper._QuestRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._QuestRecruitInfo.getDescription (Runtime class dictionary)
- gui.server_events.recruit_helper._QuestRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._QuestRecruitInfo.getLabel (Runtime class dictionary)
- gui.server_events.recruit_helper._QuestRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._QuestRecruitInfo.getEventName (Runtime class dictionary)
- gui.server_events.recruit_helper._QuestRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._QuestRecruitInfo.getNewSkillCount (Runtime class dictionary)
- gui.server_events.recruit_helper.PERSONAL_MISSIONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.recruit_helper.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.PERSONAL_MISSIONS.getAllianceChainTooltipDescr (Runtime class dictionary)
- gui.server_events.recruit_helper.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.PERSONAL_MISSIONS.sheetNoVehicleWarning (Runtime class dictionary)
- gui.server_events.recruit_helper.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.PERSONAL_MISSIONS.getMultiplierDescr (Runtime class dictionary)
- gui.server_events.recruit_helper.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.PERSONAL_MISSIONS.getAllianceName (Runtime class dictionary)
- gui.server_events.recruit_helper.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.PERSONAL_MISSIONS.chainNameByVehicleType (Runtime class dictionary)
- gui.server_events.recruit_helper.PERSONAL_MISSIONS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.PERSONAL_MISSIONS.getAllianceDetails (Runtime class dictionary)
- gui.server_events.recruit_helper - **IMPORTS** -> items.components.skills_constants (Runtime module namespace reference)
- gui.server_events.recruit_helper.CustomCrew - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.recruit_helper.CustomCrew - **DECLARES_METHOD** -> gui.server_events.recruit_helper.CustomCrew.getCrewName (Runtime class dictionary)
- gui.server_events.recruit_helper.CustomCrew - **DECLARES_METHOD** -> gui.server_events.recruit_helper.CustomCrew.hasTagInTankmen (Runtime class dictionary)
- gui.server_events.recruit_helper.CustomCrew - **DECLARES_METHOD** -> gui.server_events.recruit_helper.CustomCrew.getTankmanCrewName (Runtime class dictionary)
- gui.server_events.recruit_helper.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.server_events.recruit_helper.RecruitSourceID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.recruit_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.server_events.recruit_helper.QUESTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.recruit_helper.QUESTS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.QUESTS.getDetailsDossier (Runtime class dictionary)
- gui.server_events.recruit_helper.QUESTS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.QUESTS.getTokenTitle (Runtime class dictionary)
- gui.server_events.recruit_helper.QUESTS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.QUESTS.getBonusName (Runtime class dictionary)
- gui.server_events.recruit_helper.QUESTS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.QUESTS.getActionDescription (Runtime class dictionary)
- gui.server_events.recruit_helper.QUESTS - **DECLARES_METHOD** -> gui.server_events.recruit_helper.QUESTS.getAddBottomVehType (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper._BaseRecruitInfo.defaultRole (Runtime property descriptor)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getBarracksIcon (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getCrewCustomName (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo._getCrewCustomName (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getDynIconName (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getDescription (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getFirstName (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getLabel (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getBigIcon (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getEventName (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getIsPremium (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getRoleLevel (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo._getNationGroup (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo._getSkillsForDescr (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getEarnedSkills (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getSpecialVoiceTag (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo._getFreeSkillsForDescr (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getExpiryTimeStamp (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo._getDefaultNation (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getNewSkillCount (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getFakeTankman (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getSmallIcon (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getSourceID (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getLastSkillLevel (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getFreeXP (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getRankID (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getRoles (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getFullUserName (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getGroupName (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getSpecialIcon (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getLastName (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getExpiryTime (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getFreeSkills (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getNations (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getFakeTankmanInVehicle (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.isFemale (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getRecruitID (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_PROPERTY** -> gui.server_events.recruit_helper._BaseRecruitInfo.defaultNation (Runtime property descriptor)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo.getAllKnownSkills (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo - **DECLARES_METHOD** -> gui.server_events.recruit_helper._BaseRecruitInfo._BaseRecruitInfo__makeFakeDescriptor (Runtime class dictionary)