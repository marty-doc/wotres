# gui.game_control.epic_meta_game_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_control.epic_meta_game_ctrl
- **Objects:** 350
- **Updated:** 2026-12-02 11:05:17

## Objects

### gui.game_control.epic_meta_game_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/epic_meta_game_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 86, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AccountSettings", 
    "BigWorld", 
    "CATEGORIES_ORDER", 
    "Configs", 
    "DialogsInterface", 
    "EPIC_CHOICE_REWARD_OFFER_GIFT_TOKENS", 
    "EPIC_LAST_CYCLE_ID", 
    "EPIC_META_GAME_LIMIT_TYPE", 
    "EPIC_PERF_GROUP", 
    "EPIC_SELECT_BONUS_NAME", 
    "EpicBattleMetaGameController", 
    "EpicMetaGameSkill", 
    "EpicMetaGameSkillLevel", 
    "Event", 
    "FUNCTIONAL_FLAG", 
    "GUI_ITEM_TYPE", 
    "GUI_START_BEHAVIOR", 
    "HARDWARE_SCORE_PARAMS", 
    "IBattleResultsService", 
    "IEpicBattleMetaGameController", 
    "IEventsCache", 
    "IGlobalListener", 
    "IItemsCache", 
    "ILimitedUIController", 
    "ILobbyContext", 
    "IOffersDataProvider", 
    "IQuestsController", 
    "ISettingsCore", 
    "InfoPageScrollToSection", 
    "LEVELUP_TOKEN_TEMPLATE", 
    "LUI_RULES", 
    "Notifiable", 
    "PERFORMANCE_GROUP_LIMITS", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PeriodicNotifier", 
    "PrbAction", 
    "QUEUE_TYPE", 
    "REQ_CRITERIA", 
    "SELECTOR_BATTLE_TYPES", 
    "SeasonProvider", 
    "SelectorBattleTypesUtils", 
    "SimpleNotifier", 
    "SlotCategories", 
    "_VALID_PREBATTLE_TYPES", 
    "_logger", 
    "absolute_import", 
    "adisp", 
    "adisp_async", 
    "adisp_process", 
    "dependency", 
    "epic_helpers", 
    "event_dispatcher", 
    "first", 
    "g_clientUpdateManager", 
    "g_currentVehicle", 
    "g_prbLoader", 
    "getGraphicsEngineValue", 
    "getRankSettings", 
    "getVehicleClassFromVehicleType", 
    "i18n", 
    "insort_right", 
    "isDailyEpic", 
    "isWelcomeScreenViewed", 
    "itemgetter", 
    "iteritems", 
    "logging", 
    "nations", 
    "range", 
    "setWelcomeScreenViewed", 
    "showEpicBattlesPrimeTimeWindow", 
    "showFrontlineInfoWindow", 
    "showFrontlineWelcomeWindow", 
    "skipResponse", 
    "time_utils", 
    "typing", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.epic_meta_game_ctrl.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, User Interface

### gui.game_control.epic_meta_game_ctrl.AccountSettings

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

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.epic_meta_game_ctrl.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.epic_meta_game_ctrl.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.epic_meta_game_ctrl.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.epic_meta_game_ctrl.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.game_control.epic_meta_game_ctrl.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, User Interface

### gui.game_control.epic_meta_game_ctrl.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.epic_meta_game_ctrl.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.epic_meta_game_ctrl.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings"
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.epic_meta_game_ctrl.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.epic_meta_game_ctrl.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.epic_meta_game_ctrl.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.epic_meta_game_ctrl.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.epic_meta_game_ctrl.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.epic_meta_game_ctrl.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.game_control.epic_meta_game_ctrl.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.game_control.epic_meta_game_ctrl.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.epic_meta_game_ctrl.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.epic_meta_game_ctrl.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.epic_meta_game_ctrl.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.epic_meta_game_ctrl.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.epic_meta_game_ctrl.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### gui.game_control.epic_meta_game_ctrl.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.epic_meta_game_ctrl.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.epic_meta_game_ctrl.EPIC_LAST_CYCLE_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

epicLastCycleID

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.game_control.epic_meta_game_ctrl.EPIC_META_GAME_LIMIT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "HARDWARE_PARAMS", 
    "SYSTEM_DATA"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.epic_meta_game_ctrl.EPIC_PERF_GROUP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "HIGH_RISK", 
    "LOW_RISK", 
    "MEDIUM_RISK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.epic_meta_game_ctrl.EPIC_SELECT_BONUS_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

epicSelectToken

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 125, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "MAX_STORED_ARENAS_RESULTS", 
    "_EpicBattleMetaGameController__addSkillPointsBonus", 
    "_EpicBattleMetaGameController__analyzeClientSystem", 
    "_EpicBattleMetaGameController__battleResultsService", 
    "_EpicBattleMetaGameController__clear", 
    "_EpicBattleMetaGameController__confirmFightButtonPressEnabled", 
    "_EpicBattleMetaGameController__eventsCache", 
    "_EpicBattleMetaGameController__getQuests", 
    "_EpicBattleMetaGameController__getReceivedGift", 
    "_EpicBattleMetaGameController__getVehCriteria", 
    "_EpicBattleMetaGameController__invalidateBattleAbilities", 
    "_EpicBattleMetaGameController__invalidateBattleAbilitiesForVehicle", 
    "_EpicBattleMetaGameController__invalidateBattleAbilityItems", 
    "_EpicBattleMetaGameController__isInValidPrebattle", 
    "_EpicBattleMetaGameController__itemsCache", 
    "_EpicBattleMetaGameController__limitedUIController", 
    "_EpicBattleMetaGameController__lobbyContext", 
    "_EpicBattleMetaGameController__metaSettings", 
    "_EpicBattleMetaGameController__offersProvider", 
    "_EpicBattleMetaGameController__onAvatarBecomePlayerAndSynced", 
    "_EpicBattleMetaGameController__onEventEnded", 
    "_EpicBattleMetaGameController__onInventoryUpdate", 
    "_EpicBattleMetaGameController__onSyncCompleted", 
    "_EpicBattleMetaGameController__onTokensUpdate", 
    "_EpicBattleMetaGameController__questController", 
    "_EpicBattleMetaGameController__serverSettingsChangeBrowserHandler", 
    "_EpicBattleMetaGameController__setData", 
    "_EpicBattleMetaGameController__settingsCore", 
    "_EpicBattleMetaGameController__showBattleResults", 
    "_EpicBattleMetaGameController__timerTick", 
    "_EpicBattleMetaGameController__timerUpdate", 
    "_EpicBattleMetaGameController__updateEpic", 
    "_EpicBattleMetaGameController__updateEpicMetaGameSettings", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "fini", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCombatReserves", 
    "getCompareVisibleVehiclesList", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getEventTimeLeft", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getModeSettings", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "init", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onPrbEntitySwitched", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "showWelcomeScreenIfNeed", 
    "storeCycle"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.game_control.season_provider.SeasonProvider", 
    "skeletons.gui.game_control.IEpicBattleMetaGameController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__addSkillPointsBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__analyzeClientSystem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__confirmFightButtonPressEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__getReceivedGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__getVehCriteria

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__invalidateBattleAbilities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Security and Validation

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__invalidateBattleAbilitiesForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Security and Validation

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__invalidateBattleAbilityItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Security and Validation

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__isInValidPrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__metaSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Resources and Configuration

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__onAvatarBecomePlayerAndSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, invalidItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, Client-Server Communication, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__onEventEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__onInventoryUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, invalidItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__onTokensUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__serverSettingsChangeBrowserHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browser, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Events and Handlers

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__setData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__showBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reusableInfo, _, resultsWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__timerTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Timers and Scheduling, Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__timerUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Timers and Scheduling

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__updateEpic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__updateEpicMetaGameSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Resources and Configuration

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getCombatReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getEventTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Timers and Scheduling

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Entities and Components, Battle Logic, BigWorld Engine, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.showWelcomeScreenIfNeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkill

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "category", 
    "epicMetaGameCtrl", 
    "getSkillInfo", 
    "isActivated", 
    "levels", 
    "maxLvl", 
    "price", 
    "skillID", 
    "tags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkill.category

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkill"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkill.getSkillInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkill"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkill.isActivated

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkill"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.game_control.epic_meta_game_ctrl.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 87, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Timers and Scheduling

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Vehicles

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Progression and Economy

### gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Store and Purchases

### gui.game_control.epic_meta_game_ctrl.IEventsCache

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

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Store and Purchases

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives, Progression and Economy

### gui.game_control.epic_meta_game_ctrl.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IGlobalListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IGlobalListener"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.epic_meta_game_ctrl.IItemsCache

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

**Additional Topics:** User Interface

### gui.game_control.epic_meta_game_ctrl.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.epic_meta_game_ctrl.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IItemsCache"
}

**Additional Topics:** User Interface

### gui.game_control.epic_meta_game_ctrl.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IItemsCache"
}

**Additional Topics:** User Interface

### gui.game_control.epic_meta_game_ctrl.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IItemsCache"
}

**Additional Topics:** User Interface

### gui.game_control.epic_meta_game_ctrl.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IItemsCache"
}

**Additional Topics:** User Interface

### gui.game_control.epic_meta_game_ctrl.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IItemsCache"
}

**Additional Topics:** User Interface

### gui.game_control.epic_meta_game_ctrl.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.epic_meta_game_ctrl.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.epic_meta_game_ctrl.IQuestsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getAllAvailableQuests", 
    "getCurrentModeQuestsForVehicle", 
    "getFirstAvailableQuest", 
    "getInventoryVehicles", 
    "getQuestForVehicle", 
    "getQuestGroups", 
    "isAnyQuestAvailable", 
    "isNewbiePlayer"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.IQuestsController.getAllAvailableQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IQuestsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.IQuestsController.getCurrentModeQuestsForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IQuestsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.IQuestsController.getFirstAvailableQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IQuestsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.IQuestsController.getInventoryVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IQuestsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Vehicles

### gui.game_control.epic_meta_game_ctrl.IQuestsController.getQuestForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IQuestsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Vehicles

### gui.game_control.epic_meta_game_ctrl.IQuestsController.getQuestGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IQuestsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.IQuestsController.isAnyQuestAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IQuestsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.IQuestsController.isNewbiePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.IQuestsController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### gui.game_control.epic_meta_game_ctrl.InfoPageScrollToSection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BATTLE_SCENARIOS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.epic_meta_game_ctrl.InfoPageScrollToSection._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.InfoPageScrollToSection"
}

**Additional Topics:** User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.epic_meta_game_ctrl.SimpleNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.epic_meta_game_ctrl.SimpleNotifier._getNextNotificationDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.epic_meta_game_ctrl.SimpleNotifier"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.game_control.epic_meta_game_ctrl.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.epic_meta_game_ctrl.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.game_control.epic_meta_game_ctrl.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.epic_meta_game_ctrl.getVehicleClassFromVehicleType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.epic_meta_game_ctrl.insort_right

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

insort(a, x[, lo[, hi]])
insort_right(a, x[, lo[, hi]])

Insert item x in list a, and keep it sorted assuming a is sorted.

If x is already in a, insert it to the right of the rightmost x.

Optional args lo (default 0) and hi (default len(a)) bound the
slice of a to be searched.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.epic_meta_game_ctrl.isDailyEpic

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.epic_meta_game_ctrl.showFrontlineInfoWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (autoscrollSection=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.epic_meta_game_ctrl.showFrontlineWelcomeWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.game_control.epic_meta_game_ctrl - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.game_control.epic_meta_game_ctrl.SimpleNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.SimpleNotifier - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl - **IMPORTS** -> gui.shared.utils.SelectorBattleTypesUtils (Runtime module namespace reference)
- gui.game_control.epic_meta_game_ctrl.EPIC_META_GAME_LIMIT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl - **IMPORTS** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers (Runtime module namespace reference)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.game_control.epic_meta_game_ctrl.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.epic_meta_game_ctrl.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.epic_meta_game_ctrl.IItemsCache.items (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.epic_meta_game_ctrl.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.IItemsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IItemsCache.update (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IItemsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IItemsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IItemsCache.init (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IItemsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkill - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkill - **DECLARES_PROPERTY** -> gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkill.category (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkill - **DECLARES_PROPERTY** -> gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkill.isActivated (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkill - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkill.getSkillInfo (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **INHERITS** -> gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **INHERITS** -> gui.game_control.season_provider.SeasonProvider (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IEpicBattleMetaGameController (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__updateEpic (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__onTokensUpdate (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.fini (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__getQuests (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__confirmFightButtonPressEnabled (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.init (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__timerUpdate (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getModeSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__setData (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__onSyncCompleted (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.onDisconnected (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__invalidateBattleAbilities (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__updateEpicMetaGameSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__isInValidPrebattle (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__addSkillPointsBonus (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__onEventEnded (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.showWelcomeScreenIfNeed (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__showBattleResults (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__invalidateBattleAbilityItems (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getCombatReserves (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__analyzeClientSystem (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getEventTimeLeft (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__timerTick (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_PROPERTY** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__metaSettings (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__invalidateBattleAbilitiesForVehicle (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__onInventoryUpdate (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_PROPERTY** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.onLobbyInited (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__clear (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__getReceivedGift (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__onAvatarBecomePlayerAndSynced (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__getVehCriteria (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController._EpicBattleMetaGameController__serverSettingsChangeBrowserHandler (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.EpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getGroups (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.prefetcher (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.fini (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.questsProgress (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getCompensation (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.isStarted (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.start (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getQuests (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.waitForSync (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.stop (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.init (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.clear (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getRentAction (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getEvents (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getActions (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.update (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getItemAction (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IEventsCache - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.InfoPageScrollToSection - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.InfoPageScrollToSection - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.InfoPageScrollToSection._initialize (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IQuestsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.IQuestsController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IQuestsController.isAnyQuestAvailable (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IQuestsController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IQuestsController.getFirstAvailableQuest (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IQuestsController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IQuestsController.getAllAvailableQuests (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IQuestsController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IQuestsController.getQuestForVehicle (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IQuestsController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IQuestsController.getCurrentModeQuestsForVehicle (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IQuestsController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IQuestsController.isNewbiePlayer (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IQuestsController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IQuestsController.getQuestGroups (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IQuestsController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IQuestsController.getInventoryVehicles (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.epic_meta_game_ctrl.EPIC_PERF_GROUP - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.getNotifications (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.setManualData (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings._getValue (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.setCounters (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.getFavorites (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.clearCache (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.getCounters (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.setNotifications (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings._readSection (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings._readUserSection (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.getFilter (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.setSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.rebindKey (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.convert (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.getSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.setFavorites (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.setFilter (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.getManualData (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings._setValue (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.AccountSettings - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.Configs - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.Configs._member_type_ (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)
- gui.game_control.epic_meta_game_ctrl.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.game_control.epic_meta_game_ctrl.HARDWARE_SCORE_PARAMS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.ILimitedUIController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.ILimitedUIController - **DECLARES_PROPERTY** -> gui.game_control.epic_meta_game_ctrl.ILimitedUIController.isInited (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILimitedUIController - **DECLARES_PROPERTY** -> gui.game_control.epic_meta_game_ctrl.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILimitedUIController - **DECLARES_PROPERTY** -> gui.game_control.epic_meta_game_ctrl.ILimitedUIController.version (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILimitedUIController - **DECLARES_PROPERTY** -> gui.game_control.epic_meta_game_ctrl.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ILimitedUIController - **DECLARES_PROPERTY** -> gui.game_control.epic_meta_game_ctrl.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.SlotCategories - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.SELECTOR_BATTLE_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IBattleResultsService.getResultsVO (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IBattleResultsService.fini (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IBattleResultsService.requestResults (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IBattleResultsService.requestEmblem (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IBattleResultsService.clear (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IBattleResultsService.postResult (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IBattleResultsService.init (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IBattleResultsService - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.PeriodicNotifier - **INHERITS** -> gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.PeriodicNotifier - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.game_control.epic_meta_game_ctrl - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.epic_meta_game_ctrl.ISettingsCore.isReady (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ISettingsCore.applySetting (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ISettingsCore.fini (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.epic_meta_game_ctrl.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ISettingsCore.packSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ISettingsCore.clear (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.epic_meta_game_ctrl.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ISettingsCore.init (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ISettingsCore.getSetting (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.epic_meta_game_ctrl.ISettingsCore.storages (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.epic_meta_game_ctrl.ISettingsCore.options (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ISettingsCore.applySettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl - **IMPORTS** -> adisp (Runtime module namespace reference)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.stop (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.update (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.fini (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.init (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider - **DECLARES_PROPERTY** -> gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.start (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.IOffersDataProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.epic_meta_game_ctrl.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.epic_meta_game_ctrl.Notifiable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.Notifiable - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.Notifiable.startNotification (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.Notifiable - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.Notifiable.addNotificators (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.Notifiable - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.Notifiable.clearNotification (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.Notifiable - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.Notifiable.stopNotification (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.Notifiable - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.Notifiable.addNotificator (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider._PERIOD_INFO_CLASS (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider.getQuestsTimerLeft (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider._hasPrimeStatusServer (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider._createSeason (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider.getTimer (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider.getCurrentOrNextActiveCycleNumber (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider._SeasonProvider__getNow (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider.getLeftTimeToPrimeTimesEnd (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider.getPreviousSeason (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider.hasAnySeason (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider._getHostList (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider._getAlertBlockData (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider._getAllPeripheryIDs (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider.isBattlesPossible (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider.getSeasonsPassed (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider.hasPrimeTimesLeftForCurrentCycle (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider.isFrozen (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider.getAllSeasons (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider.hasAvailablePrimeTimeServers (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider._SeasonProvider__getSeasonSettings (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider.getPrimeTimesForDay (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider.isNotSet (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider.getNextSeason (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider.getEventEndTimestamp (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider.getCurrentCycleID (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider.isAvailable (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider.getClosestStateChangeTime (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider.getSeason (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider.getCurrentCycleInfo (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider.getPeriodInfo (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider.getPrimeTimes (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider.getMinNonZeroPrimeDelta (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider.hasPrimeTimesPassedForCurrentCycle (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider.isInPrimeTime (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider._ALERT_DATA_CLASS (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider.isWithinSeasonTime (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider.getCurrentSeason (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider.getPrimeTimeStatus (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.SeasonProvider - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.SeasonProvider.hasConfiguredPrimeTimeServers (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.game_control.epic_meta_game_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.epic_meta_game_ctrl.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.range - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.range.count (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.range - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.range.index (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.range - **DECLARES_PROPERTY** -> gui.game_control.epic_meta_game_ctrl.range.stop (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.range - **DECLARES_PROPERTY** -> gui.game_control.epic_meta_game_ctrl.range.start (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.range - **DECLARES_PROPERTY** -> gui.game_control.epic_meta_game_ctrl.range.step (Runtime property descriptor)
- gui.game_control.epic_meta_game_ctrl.range - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.range._newrange__getitem_slice (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.game_control.epic_meta_game_ctrl.itemgetter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.epic_meta_game_ctrl.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.game_control.epic_meta_game_ctrl.EpicMetaGameSkillLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.epic_meta_game_ctrl - **IMPORTS** -> Event (Runtime module namespace reference)