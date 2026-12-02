# gui.game_control.AwardController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.AwardController
- **Objects:** 350
- **Updated:** 2026-12-02 11:05:07

## Objects

### gui.game_control.AwardController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/AwardController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 264, 
  "attribute_names": [
    "ADVANCED_ACHIEVEMENT_TYPES", 
    "ARENA_BONUS_TYPE", 
    "ARENA_BONUS_TYPE_TO_SM_TYPE_BATTLE_RESULT", 
    "AccountSettings", 
    "AccountSettingsHelper", 
    "ArenaType", 
    "AwardController", 
    "AwardHandler", 
    "BADGES_BLOCK", 
    "BadgesInvoiceHandler", 
    "BattleMattersQuestsHandler", 
    "BattlePassBuyEmptyHandler", 
    "BattlePassCapHandler", 
    "BattlePassRewardHandler", 
    "BattlePassRewardReason", 
    "BattlePassStyleReceivedHandler", 
    "BattleQuestsAutoWindowHandler", 
    "BigWorld", 
    "BlueprintBonusTypes", 
    "BlueprintTypes", 
    "CHALLENGES_FAIL_QUEST_POSTFIX", 
    "CHAMPION_BADGES_BY_BRANCH", 
    "CHAMPION_BADGE_AT_OPERATION_ID", 
    "COLLECTOR20_BADGE_IDS", 
    "COLLECTOR20_MEDAL_ID", 
    "CREDITS_VALUE_KEY", 
    "CREW_BOOK_DISPLAYED_AWARDS_COUNT", 
    "ChallengeMainRewardTypes", 
    "ChallengeTokenType", 
    "ChallengesAchievesFormatter", 
    "ChallengesFailHandler", 
    "ChallengesWinHandler", 
    "ClanSupplyPurchaseHandler", 
    "Collector20RewardHandler", 
    "CollectorVehicleConsts", 
    "CrewBooksQuestHandler", 
    "CustomizationEvent", 
    "CustomizationRewardHandler", 
    "DB_ID_TO_RECORD", 
    "DOSSIER_TYPE", 
    "DailyQuestHandler", 
    "DailyQuestHandlerBase", 
    "DedicationReward", 
    "DialogsInterface", 
    "DynamicBonusHandler", 
    "EVENT_BUS_SCOPE", 
    "EVENT_TYPE", 
    "EliteWindowHandler", 
    "EmailConfirmationQuestHandler", 
    "FAIRPLAY_EXCLUDED_ARENA_BONUS_TYPES", 
    "FREE_XP_VALUE_KEY", 
    "GFNotificationTemplates", 
    "GOLD_VALUE_KEY", 
    "GOODIE_TARGET_TYPE", 
    "GOODIE_VARIETY", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "GoodiesBonus", 
    "IAppLoader", 
    "IAwardController", 
    "IBattleMattersController", 
    "IBattlePassController", 
    "IChallengesController", 
    "ICustomizationService", 
    "IEventsCache", 
    "IGlobalListener", 
    "IGoodiesCache", 
    "IGuiLoader", 
    "IHangarSpace", 
    "IItemsCache", 
    "ILimitedUIController", 
    "IMapboxController", 
    "INVOICE_ASSET", 
    "INotificationWindowController", 
    "IPurchaseCache", 
    "IRankedBattlesController", 
    "ISeniorityAwardsController", 
    "ISettingsCore", 
    "ISoundsController", 
    "ISystemMessages", 
    "ITEM_TYPE_INDICES", 
    "IViewLifecycleHandler", 
    "IWinbackController", 
    "IWotPlusController", 
    "LUI_RULES", 
    "LootCongratsTypes", 
    "MESSENGER", 
    "MIN_LEVEL", 
    "MapBoxAwardsViewWindow", 
    "MapboxProgressionRewardHandler", 
    "MarkByInvoiceHandler", 
    "MarkByQuestHandler", 
    "MotiveQuestsWindowHandler", 
    "MultiTypeServiceChannelHandler", 
    "MultipleProductAwardRewardsMainPacker", 
    "NAMES", 
    "NO_AWARD_LIST_FINISHED_QUEST", 
    "NO_AWARD_LIST_HONOR_POSTFIX", 
    "OnceOnlyHints", 
    "OrderedDict", 
    "PENALTY_TYPES", 
    "PERSONAL_MISSIONS_GROUP", 
    "PMAdvancedOperationAwardHandler", 
    "PMAdvancedVehicleDetailHandler", 
    "PM_FINAL_TOKEN_QUEST_IDS_BY_OPERATION_ID", 
    "PREMIUM_TYPE", 
    "PersonalMissionAutoWindowHandler", 
    "PersonalMissionBonusHandler", 
    "PersonalMissionByAwardListHandler", 
    "PersonalMissionOperationAwardHandler", 
    "PersonalMissionOperationUnlockedHandler", 
    "PersonalMissionWindowAfterBattleHandler", 
    "PersonalMissionsEvent", 
    "PiggyBankOpenHandler", 
    "PrestigeAwardWindowHandler", 
    "PrestigeMilestonesAwardWindowHandler", 
    "ProgressiveItemsRewardHandler", 
    "ProgressiveRewardHandler", 
    "PunishWindowHandler", 
    "PurchaseHandler", 
    "QUEST_AWARD_POSTFIX", 
    "R", 
    "RANKED_CURRENT_AWARDS_BUBBLE_YEAR_REACHED", 
    "RANKED_YEAR_POSITION", 
    "REWARDS_VIEW_TYPES", 
    "RankedQuestsHandler", 
    "Rarity", 
    "RecruitHandler", 
    "RenewableSubscriptionHandler", 
    "SCH_CLIENT_MSG_TYPE", 
    "SOUND", 
    "SPEAKERS_CONFIG", 
    "SPEAKERS_DEVICE", 
    "SYSTEM_MESSAGES", 
    "SYS_MESSAGE_TYPE", 
    "SeniorityAwardsWindowHandler", 
    "ServiceChannelHandler", 
    "SoundDeviceHandler", 
    "SystemMessages", 
    "TelecomHandler", 
    "TelecomReceivedInvoiceFormatter", 
    "TimeFormatter", 
    "TokenQuestsWindowHandler", 
    "VIEW_ALIAS", 
    "VehicleCollectorAchievementHandler", 
    "VehiclesBonus", 
    "ViewKey", 
    "ViewLifecycleWatcher", 
    "WinbackQuestHandler", 
    "WinbackRewardWindow", 
    "WindowNotificationCommand", 
    "YEAR_AWARD_SELECTABLE_OPT_DEVICE_PREFIX", 
    "_NonOverlappingStarBehaviorDescr", 
    "_NonOverlappingViewsLifecycleHandler", 
    "_POPUP_RECORDS", 
    "_getBlueprintActualBonus", 
    "_logger", 
    "_showDailyQuestEpicRewardScreen", 
    "absolute_import", 
    "adisp_process", 
    "award_events", 
    "awards", 
    "backport", 
    "chain", 
    "checkIsFirstProgressionDecalOnVehicle", 
    "collectAwardControllerHandlers", 
    "collectSeniorityAwardsExtraRewards", 
    "deepcopy", 
    "defaultEventMethod", 
    "dependency", 
    "events", 
    "extractBonuses", 
    "filter", 
    "findFirst", 
    "first", 
    "formatRewardCategoryForUI", 
    "functools", 
    "g_eventBus", 
    "g_messengerEvents", 
    "g_playerEvents", 
    "get3DStyleProgressToken", 
    "getAchievementFactory", 
    "getBranchByOperationId", 
    "getFairplayViolationLocale", 
    "getFragmentType", 
    "getIdxFromQuestID", 
    "getMergedBonusesFromDicts", 
    "getPenaltyTypeAndViolationName", 
    "getProgressiveRewardBonuses", 
    "getServiceBonuses", 
    "getStyleInfoForChapter", 
    "getTillTimeByResource", 
    "hasVehiclePrestige", 
    "i18n", 
    "isACEmailConfirmationQuest", 
    "isChallengeQuest", 
    "isDailyQuest", 
    "isPMAdvancedOperationFinishedQuest", 
    "isPMNoAwardListMilestone", 
    "isPopupsWindowsOpenDisabled", 
    "isPostProgressionChapter", 
    "isWithoutAwardListBranchQuest", 
    "iteritems", 
    "itervalues", 
    "listvalues", 
    "logging", 
    "multipleBattlePassPurchasedEventMethod", 
    "namedtuple", 
    "needShowPrestigeMilestonesRewardWindow", 
    "needShowPrestigeRewardWindow", 
    "openRewardScreens", 
    "packStartEvent", 
    "packToken", 
    "parseChallengeQuestId", 
    "partial", 
    "personal_missions", 
    "pushGFNotification", 
    "quests_events", 
    "range", 
    "ranked_helpers", 
    "recruit_helper", 
    "registerAwardControllerHandlers", 
    "safeExecute", 
    "showBadgeInvoiceAwardWindow", 
    "showBanWindow", 
    "showBattlePass", 
    "showBattlePassAwardsWindow", 
    "showBattlePassVehicleAwardWindow", 
    "showChallengesAwardsWindow", 
    "showClanSupplyRewardWindow", 
    "showCollector20RewardWindow", 
    "showCurrencyReserveAwardWindow", 
    "showCustomizationRarityAwardScreen", 
    "showDedicationRewardWindow", 
    "showDynamicAward", 
    "showEliteWindow", 
    "showMultiAwardWindow", 
    "showPMAdvancedRewardsWindow", 
    "showPenaltyWindow", 
    "showPrestigeRewardWindow", 
    "showProgressionRequiredStyleUnlockedWindow", 
    "showProgressiveItemsRewardWindow", 
    "showProgressiveRewardAwardWindow", 
    "showRankedSeasonCompleteView", 
    "showRankedSelectableReward", 
    "showRankedYearAwardWindow", 
    "showRankedYearLBAwardWindow", 
    "showRenewableSubscriptionRewardDialog", 
    "showSeniorityRewardAwardWindow", 
    "showSeniorityRewardVehiclesWindow", 
    "showSteamEmailConfirmRewardsView", 
    "showWarningWindow", 
    "typing", 
    "vehicles_core", 
    "viewitems", 
    "viewvalues", 
    "weakref", 
    "wg_async"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.AccountSettings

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

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.game_control.AwardController.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, User Interface

### gui.game_control.AwardController.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.game_control.AwardController.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.AwardController.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.AwardController.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.AwardController.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.game_control.AwardController.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.game_control.AwardController.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.game_control.AwardController.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.AwardController.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Resources and Configuration

### gui.game_control.AwardController.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.AwardController.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.AwardController.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.AwardController.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### gui.game_control.AwardController.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.game_control.AwardController.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.AwardController.AwardController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_AwardController__postponeAwards", 
    "appLoader", 
    "canShow", 
    "eventsCache", 
    "fini", 
    "handlePostponed", 
    "hasBehaviorOnStart", 
    "init", 
    "onAccountBecomeNonPlayer", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDequeued", 
    "onDisconnected", 
    "onLobbyInited", 
    "onPlayerStateChanged", 
    "onSettingsChanged", 
    "onUnitFlagsChanged", 
    "postponeOrCall", 
    "settingsCore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IAwardController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.AwardController._AwardController__postponeAwards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AwardController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.AwardController.canShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AwardController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.AwardController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AwardController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.AwardController.handlePostponed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AwardController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.AwardController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AwardController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.AwardController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AwardController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.AwardController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AwardController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.AwardController.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AwardController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.AwardController.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AwardController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking

### gui.game_control.AwardController.AwardController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AwardController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.AwardController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AwardController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.AwardController.onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, roster, accountInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AwardController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.AwardController.onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AwardController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.AwardController.AwardController.onUnitFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AwardController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.AwardController.postponeOrCall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.AwardController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.AwardController.BADGES_BLOCK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

playerBadges

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.BadgesInvoiceHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_showAward", 
    "_showWindow"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.BadgesInvoiceHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.BadgesInvoiceHandler"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.BadgesInvoiceHandler._showWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (badge)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.BadgesInvoiceHandler"
}

**Additional Topics:** User Interface, Sound and Audio, Equipment and Consumables, Events and Handlers

### gui.game_control.AwardController.BattlePassCapHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_BattlePassCapHandler__battlePassController", 
    "_showAward"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.BattlePassCapHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.BattlePassCapHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.BattlePassRewardHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattlePassRewardHandler__battlePass", 
    "_BattlePassRewardHandler__notificationMgr", 
    "_showAward"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.BattlePassRewardHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.BattlePassRewardHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.BattlePassStyleReceivedHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_BattlePassStyleReceivedHandler__battlePassController", 
    "_BattlePassStyleReceivedHandler__itemsCache", 
    "_BattlePassStyleReceivedHandler__showAward", 
    "_showAward", 
    "fini"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Events and Handlers

### gui.game_control.AwardController.BattlePassStyleReceivedHandler._BattlePassStyleReceivedHandler__showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.BattlePassStyleReceivedHandler"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Events and Handlers

### gui.game_control.AwardController.BattlePassStyleReceivedHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.BattlePassStyleReceivedHandler"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Events and Handlers

### gui.game_control.AwardController.BattlePassStyleReceivedHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.BattlePassStyleReceivedHandler"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Equipment and Consumables, Events and Handlers

### gui.game_control.AwardController.BattleQuestsAutoWindowHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_BRANCHES_SHOW_ORDER", 
    "_BattleQuestsAutoWindowHandler__questShowOrderKey", 
    "_getContext", 
    "_getSysMsgTypes", 
    "_isAppropriate", 
    "_showAward", 
    "_showWindow"
  ], 
  "bases": [
    "gui.game_control.AwardController.MultiTypeServiceChannelHandler"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.game_control.AwardController.BattleQuestsAutoWindowHandler._BattleQuestsAutoWindowHandler__questShowOrderKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.BattleQuestsAutoWindowHandler"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.game_control.AwardController.BattleQuestsAutoWindowHandler._getContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (uniqueQuestID, completedQuests, completedQuestUniqueIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.BattleQuestsAutoWindowHandler"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.game_control.AwardController.BattleQuestsAutoWindowHandler._getSysMsgTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.BattleQuestsAutoWindowHandler"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.game_control.AwardController.BattleQuestsAutoWindowHandler._isAppropriate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.BattleQuestsAutoWindowHandler"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.game_control.AwardController.BattleQuestsAutoWindowHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.BattleQuestsAutoWindowHandler"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.game_control.AwardController.BattleQuestsAutoWindowHandler._showWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest, context)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.BattleQuestsAutoWindowHandler"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.game_control.AwardController.BlueprintTypes

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "blueprints.BlueprintTypes.BlueprintTypes"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.ChallengesAchievesFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_processTokens"
  ], 
  "bases": [
    "messenger.formatters.service_channel.QuestAchievesFormatter"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.ChallengesAchievesFormatter._processTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.ChallengesAchievesFormatter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.AwardController.Collector20RewardHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_Collector20RewardHandler__ALLOWED_RECORDS", 
    "_Collector20RewardHandler__clear", 
    "_Collector20RewardHandler__guiLoader", 
    "_Collector20RewardHandler__isBuyVehicleViewLoaded", 
    "_Collector20RewardHandler__limitedUIController", 
    "_Collector20RewardHandler__setAwards", 
    "_Collector20RewardHandler__showCollector20RewardWindow", 
    "_Collector20RewardHandler__systemMessages", 
    "_needToShowAward", 
    "_showAward", 
    "fini"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.AwardController.Collector20RewardHandler._Collector20RewardHandler__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.Collector20RewardHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.AwardController.Collector20RewardHandler._Collector20RewardHandler__isBuyVehicleViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.Collector20RewardHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.game_control.AwardController.Collector20RewardHandler._Collector20RewardHandler__setAwards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.Collector20RewardHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.AwardController.Collector20RewardHandler._Collector20RewardHandler__showCollector20RewardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.Collector20RewardHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.game_control.AwardController.Collector20RewardHandler._needToShowAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.Collector20RewardHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.AwardController.Collector20RewardHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.Collector20RewardHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.AwardController.Collector20RewardHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.Collector20RewardHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.AwardController.CrewBooksQuestHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_needToShowAward", 
    "_showAward"
  ], 
  "bases": [
    "gui.game_control.AwardController.MultiTypeServiceChannelHandler"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.CrewBooksQuestHandler._needToShowAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.CrewBooksQuestHandler"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.CrewBooksQuestHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.CrewBooksQuestHandler"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.EmailConfirmationQuestHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_needToShowAward", 
    "_showAward", 
    "fini"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.EmailConfirmationQuestHandler._needToShowAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.EmailConfirmationQuestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.EmailConfirmationQuestHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.EmailConfirmationQuestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.EmailConfirmationQuestHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.EmailConfirmationQuestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.FREE_XP_VALUE_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

freeXP

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.IEventsCache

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

### gui.game_control.AwardController.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.AwardController.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.IHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.AwardController.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.AwardController.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.AwardController.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.AwardController.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.game_control.AwardController.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.game_control.AwardController.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.AwardController.ISeniorityAwardsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "claimReward", 
    "claimVehicleRewardTokenPattern", 
    "completedSeniorityAwardsQuests", 
    "config", 
    "getAvailableVehicleSelectionRewards", 
    "getCategoryForQuests", 
    "getSACoin", 
    "getSeniorityLevel", 
    "getTestGroupForQuests", 
    "getVehicleSelectionQuestReward", 
    "getVehicleSelectionRewards", 
    "getVehiclesForSelectionCount", 
    "isAvailable", 
    "isEligibleToReward", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isNeedToShowNotificationBullet", 
    "isNeedToShowRewardNotification", 
    "isNotificationBlocked", 
    "isNotificationClockOn", 
    "isRewardReceived", 
    "isVehicleSelectionAvailable", 
    "isVehicleSelectionQuestCompleted", 
    "markRewardReceived", 
    "maxCategory", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onQuestsReceived", 
    "onUpdated", 
    "onVehicleSelectionChanged", 
    "pendingReminderTimestamp", 
    "rewardCategory", 
    "showRewardHangarNotification", 
    "testGroup", 
    "timeLeft", 
    "vehicleSelectionQuestPattern", 
    "vehicleSelectionQuestPrefix", 
    "vehicleSelectionToken", 
    "yearTier", 
    "yearsInGame"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.ISeniorityAwardsController.claimReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.AwardController.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.AwardController.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.AwardController.ISeniorityAwardsController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.AwardController.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.AwardController.ISeniorityAwardsController.getCategoryForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.AwardController.ISeniorityAwardsController.getSACoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.ISeniorityAwardsController.getSeniorityLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (completedQuests, regexp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.ISeniorityAwardsController.getTestGroupForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.AwardController.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### gui.game_control.AwardController.ISeniorityAwardsController.getVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.game_control.AwardController.ISeniorityAwardsController.getVehiclesForSelectionCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.AwardController.ISeniorityAwardsController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.ISeniorityAwardsController.isEligibleToReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.AwardController.ISeniorityAwardsController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.ISeniorityAwardsController.isEntryPointEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.AwardController.ISeniorityAwardsController.isNeedToShowRewardNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Social Features and Communication

### gui.game_control.AwardController.ISeniorityAwardsController.isNotificationBlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.AwardController.ISeniorityAwardsController.isNotificationClockOn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.AwardController.ISeniorityAwardsController.isRewardReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.AwardController.ISeniorityAwardsController.isVehicleSelectionAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.AwardController.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.game_control.AwardController.ISeniorityAwardsController.markRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.AwardController.ISeniorityAwardsController.maxCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.ISeniorityAwardsController.pendingReminderTimestamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.ISeniorityAwardsController.rewardCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.AwardController.ISeniorityAwardsController.showRewardHangarNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.game_control.AwardController.ISeniorityAwardsController.testGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.ISeniorityAwardsController.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.game_control.AwardController.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.game_control.AwardController.ISeniorityAwardsController.vehicleSelectionToken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.AwardController.ISeniorityAwardsController.yearTier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.ISeniorityAwardsController.yearsInGame

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.ISeniorityAwardsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.ISystemMessages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.AwardController.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.ISystemMessages"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.AwardController.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.AwardController.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.AwardController.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.AwardController.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.AwardController.MESSENGER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1328, 
  "attribute_names": [
    "BATTLE_HISTORY_DOWNMESSAGE", 
    "BATTLE_HISTORY_HEADER", 
    "BATTLE_HISTORY_LATESTMESSAGE", 
    "BATTLE_HISTORY_TITLE", 
    "BATTLE_HISTORY_UPMESSAGE", 
    "BATTLE_RECEIVERS_CHATISLOCKED", 
    "BATTLE_RECEIVERS_CHATISLOCKEDCOUNTRYCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDOTHERCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDPARENTALCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDTOOLTIP", 
    "BATTLE_RECEIVERS_COMMON", 
    "BATTLE_RECEIVERS_SQUAD", 
    "BATTLE_RECEIVERS_TEAM", 
    "BATTLE_TOOLTIPS_CANCEL", 
    "BATTLE_TOOLTIPS_CHANGERECEIVER", 
    "BATTLE_TOOLTIPS_DEFAULT", 
    "BATTLE_TOOLTIPS_DURINGCHAT", 
    "BATTLE_TOOLTIPS_MUTEPLAYER", 
    "BATTLE_TOOLTIPS_SEND", 
    "BATTLE_TOOLTIPS_STARTCHAT", 
    "BATTLE_TOOLTIPS_TOXICMESSAGE", 
    "BATTLE_TOOLTIPS_USINGCHAT", 
    "BATTLE_TOOLTIPS_WITHSQUAD", 
    "BATTLE_UNKNOWN_ALLY", 
    "BATTLE_UNKNOWN_ENEMY", 
    "CHAT_ACTION_BROADCAST_BATTLE_MESSAGE", 
    "CHAT_ACTION_BROADCAST_UNIT_MESSAGE", 
    "CHAT_ACTION_ENUM", 
    "CHAT_ACTION_FIND_USERS_BY_NAME", 
    "CHAT_ACTION_GET_VOIP_CREDENTIALS", 
    "CHAT_ERROR_CANNOT_BAN_ONESELF", 
    "CHAT_ERROR_ENUM", 
    "CHAT_ERROR_GENERIC_ERROR", 
    "CHAT_ERROR_IS_BUSY", 
    "CHAT_ERROR_NOT_ALLOWED", 
    "CHAT_ERROR_NOT_READY", 
    "CHAT_ERROR_USER_NOT_FOUND", 
    "CHAT_ERROR_WRONG_ARGS", 
    "CHAT_KOREAMESSAGE_CURFEW", 
    "CHAT_KOREAMESSAGE_DAILYLIMIT", 
    "CHAT_KOREAMESSAGE_WEEKLYLIMIT", 
    "CHAT_PARENTCONTROLMESSAGE_TIMELIMIT", 
    "CHAT_PERSONALMESSAGE_WARNINGBODY", 
    "CHAT_PERSONALMESSAGE_WARNINGHEAD", 
    "CHAT_POSTBATTLESHARING_LABEL", 
    "CHAT_TOXICMESSAGES_BLOCKEDMESSAGE", 
    "CLIENT_ACTION_ADD_FRIEND", 
    "CLIENT_ACTION_ADD_GROUP", 
    "CLIENT_ACTION_ADD_IGNORED", 
    "CLIENT_ACTION_APPROVE_FRIENDSHIP", 
    "CLIENT_ACTION_CANCEL_FRIENDSHIP", 
    "CLIENT_ACTION_CHANGE_GROUP", 
    "CLIENT_ACTION_CREATE_USER_ROOM", 
    "CLIENT_ACTION_ENUM", 
    "CLIENT_ACTION_FIND_USERS_BY_PREFIX", 
    "CLIENT_ACTION_JOIN_USER_ROOM", 
    "CLIENT_ACTION_LEAVE_USER_ROOM", 
    "CLIENT_ACTION_REMOVE_FRIEND", 
    "CLIENT_ACTION_REMOVE_IGNORED", 
    "CLIENT_ACTION_REMOVE_NOTE", 
    "CLIENT_ACTION_RQ_FRIENDSHIP", 
    "CLIENT_ACTION_RQ_HISTORY", 
    "CLIENT_ACTION_SEARCH_USER_ROOM", 
    "CLIENT_ACTION_SEND_MESSAGE", 
    "CLIENT_ACTION_SET_MUTE", 
    "CLIENT_ACTION_SET_NOTE", 
    "CLIENT_ACTION_UNSET_MUTE", 
    "CLIENT_BATTLE_ROYALE_SQUAD_DISABLEVOIP", 
    "CLIENT_COMMENDATIONS_COMMS_MUTUAL", 
    "CLIENT_COMMENDATIONS_COMMS_RECEIVED", 
    "CLIENT_COMMENDATIONS_COMMS_SENT", 
    "CLIENT_COMP7_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_ALLIES", 
    "CLIENT_DYNSQUAD_CREATED_ENEMIES", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_USER", 
    "CLIENT_DYNSQUAD_INVITERECEIVED", 
    "CLIENT_DYNSQUAD_INVITERECEIVED_ANONYMIZED", 
    "CLIENT_DYNSQUAD_INVITESENT", 
    "CLIENT_ERRORS_COMMANDINCOOLDOWN_SUSPENDEDTEXT", 
    "CLIENT_ERROR_ACTION_IN_COOLDOWN", 
    "CLIENT_ERROR_ACTION_IN_COOLDOWN_WO_PERIOD", 
    "CLIENT_ERROR_BROADCASTINCOOLDOWN", 
    "CLIENT_ERROR_CHANNEL_ENUM", 
    "CLIENT_ERROR_CHANNEL_LIMIT_REACHED", 
    "CLIENT_ERROR_CHANNEL_NAME_ALREADY_EXISTS", 
    "CLIENT_ERROR_CHANNEL_NAME_EMPTY", 
    "CLIENT_ERROR_CHANNEL_NAME_INVALID", 
    "CLIENT_ERROR_CHANNEL_PASSWORDS_NOT_EQUALS", 
    "CLIENT_ERROR_CHANNEL_PASSWORD_EMPTY", 
    "CLIENT_ERROR_CHANNEL_PASSWORD_INVALID", 
    "CLIENT_ERROR_CHANNEL_RETYPE_EMPTY", 
    "CLIENT_ERROR_CHANNEL_RETYPE_INVALID", 
    "CLIENT_ERROR_COMMANDINCOOLDOWN_LIMITED", 
    "CLIENT_ERROR_COMMANDINCOOLDOWN_UNLIMITED", 
    "CLIENT_ERROR_COMMAND_GENERIC_ERROR", 
    "CLIENT_ERROR_COMMAND_IN_COOLDOWN_WO_NAME", 
    "CLIENT_ERROR_COMMAND_NOT_SUPPORTED", 
    "CLIENT_ERROR_COMMAND_WRONG_BAN_PERIOD", 
    "CLIENT_ERROR_COMMAND_WRONG_BAN_TYPE", 
    "CLIENT_ERROR_COMMAND_WRONG_PLAYER_NAME", 
    "CLIENT_ERROR_CONTACT_BLOCK_ITEM_EXISTS", 
    "CLIENT_ERROR_CONTACT_BLOCK_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_CONTACT_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_ENUM", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_APPROVED", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_CANCELED", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_RQ_PROCESS", 
    "CLIENT_ERROR_CONTACT_GROUP_EMPTY", 
    "CLIENT_ERROR_CONTACT_GROUP_EXISTS", 
    "CLIENT_ERROR_CONTACT_GROUP_INVALID_NAME", 
    "CLIENT_ERROR_CONTACT_GROUP_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_MUTED_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_NOTE_EMPTY", 
    "CLIENT_ERROR_CONTACT_NOTE_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_ROSTER_ITEM_EXISTS", 
    "CLIENT_ERROR_CONTACT_ROSTER_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_LIMIT_CHANNEL_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_ENUM", 
    "CLIENT_ERROR_LIMIT_GROUP_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_MAX_BLOCK_ITEMS", 
    "CLIENT_ERROR_LIMIT_MAX_GROUP", 
    "CLIENT_ERROR_LIMIT_MAX_ROSTER_ITEMS", 
    "CLIENT_ERROR_LIMIT_NOTE_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_PWD_INVALID_LENGTH", 
    "CLIENT_ERROR_SHARED_DBID_INVALID", 
    "CLIENT_ERROR_SHARED_ENUM", 
    "CLIENT_ERROR_SHARED_GENERIC", 
    "CLIENT_ERROR_SHARED_LOCKED", 
    "CLIENT_ERROR_SHARED_NAME_EMPTY", 
    "CLIENT_ERROR_SHARED_NAME_INVALID", 
    "CLIENT_ERROR_SHARED_NOT_CONNECTED", 
    "CLIENT_ERROR_SHARED_NOT_SUPPORTED", 
    "CLIENT_ERROR_SHARED_TRY_LATER", 
    "CLIENT_ERROR_SHARED_WAITING_BEFORE_START", 
    "CLIENT_ERROR_SHARED_WRONG_ARGS", 
    "CLIENT_INFORMATION_ADDTOFRIENDS_MESSAGE", 
    "CLIENT_INFORMATION_ADDTOIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_ADDTOTMPIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_EMPTYSEARCHRESULT_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMFRIENDS_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMTMPIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_SETMUTED_MESSAGE", 
    "CLIENT_INFORMATION_UNSETMUTED_MESSAGE", 
    "CLIENT_WARNING_AFKWARNING_MESSAGE", 
    "CLIENT_WARNING_EMPTYUSERSEARCHTOKEN_MESSAGE", 
    "CLIENT_WARNING_EMPTYUSERSEARCHTOKEN_TITLE", 
    "CLIENT_WARNING_INVALIDUSERSEARCHTOKEN_MESSAGE", 
    "CLIENT_WARNING_INVALIDUSERSEARCHTOKEN_TITLE", 
    "COMMAND_ACCEPTINVITE", 
    "COMMAND_ADDFRIEND", 
    "COMMAND_ADDIGNORED", 
    "COMMAND_BROADCAST", 
    "COMMAND_CREATECHATCHANNEL", 
    "COMMAND_CREATEINVITE", 
    "COMMAND_CREATEPRIVATE", 
    "COMMAND_FINDCHATCHANNELS", 
    "COMMAND_FINDUSER", 
    "COMMAND_GETACTIVEINVITES", 
    "COMMAND_GETARCHIVEINVITES", 
    "COMMAND_GETMEMBERSCOUNT", 
    "COMMAND_LEAVECHATCHANNEL", 
    "COMMAND_REJECTINVITE", 
    "COMMAND_REMOVEFRIEND", 
    "COMMAND_REMOVEIGNORED", 
    "COMMAND_REQUESTCHATCHANNELMEMBERS", 
    "COMMAND_REQUESTSYSTEMCHATCHANNELS", 
    "COMMAND_SETMUTED", 
    "COMMAND_SUCCESS_ENUM", 
    "COMMAND_SUCCESS_USERBAN", 
    "COMMAND_SUCCESS_USERUNBAN", 
    "COMMAND_UNSETMUTED", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY_HEADER", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_APPLY_HEADER", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_APPLY_HEADER", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_MANAGEGROUPVIEW_TOOLTIPS_INPUT", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_ADD", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_ADD_BODY", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_ADD_HEADER", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_SEARCH_BODY", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_SEARCH_HEADER", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_SEARCHCREDENTIALS_BODY", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_SEARCHDISABLED_BODY", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_APPLY_HEADER", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_TOOLTIPS_BTNS_ADDGROUP_BODY", 
    "CONTACTS_TOOLTIPS_BTNS_ADDGROUP_HEADER", 
    "CONTACTS_TOOLTIPS_BTNS_EXTERNALSEARCH_BODY", 
    "CONTACTS_TOOLTIPS_BTNS_EXTERNALSEARCH_HEADER", 
    "CONTACTS_TOOLTIPS_BTNS_SEARCH_BODY", 
    "CONTACTS_TOOLTIPS_BTNS_SEARCH_HEADER", 
    "CONTACTS_TOOLTIPS_BTNS_SETTINGS_BODY", 
    "CONTACTS_TOOLTIPS_BTNS_SETTINGS_HEADER", 
    "CONTACTS_TOOLTIPS_SEARCHINPUT_CREDENTIALS", 
    "CUSTOM_CLIENT_ACTION_ADMIN_CHAT_COMMAND", 
    "DIALOGS_BSCHANNEL_CONTEXT_KICKPLAYER", 
    "DIALOGS_CHANNELS_BUTTONS_CLOSE", 
    "DIALOGS_CHANNELS_BUTTONS_CREATE", 
    "DIALOGS_CHANNELS_BUTTONS_SEARCHANDJOIN", 
    "DIALOGS_CHANNELS_TITLE", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_BUTTONS_CLOSE", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_BUTTONS_CONNECT", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_ERRORS_INVALIDPASSWORD_MESSAGE", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_ERRORS_INVALIDPASSWORD_TITLE", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_LABELS_INFO", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_LABELS_PASSWORD", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_LABELS_WARRNING", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_TITLE", 
    "DIALOGS_CONTACTS_BUTTONS_CLOSE", 
    "DIALOGS_CONTACTS_CONTACT_ADDTOCLAN", 
    "DIALOGS_CONTACTS_CONTACT_ADDTOFRIENDS", 
    "DIALOGS_CONTACTS_CONTACT_ADDTOIGNORED", 
    "DIALOGS_CONTACTS_CONTACT_COPYTOCLIPBORAD", 
    "DIALOGS_CONTACTS_CONTACT_CREATEPRIVATECHANNEL", 
    "DIALOGS_CONTACTS_CONTACT_MONEYTRANSFER", 
    "DIALOGS_CONTACTS_CONTACT_REMOVEFROMFRIENDS", 
    "DIALOGS_CONTACTS_CONTACT_REMOVEFROMIGNORED", 
    "DIALOGS_CONTACTS_CONTACT_USERINFO", 
    "DIALOGS_CONTACTS_GROUP_SORTBYNAME", 
    "DIALOGS_CONTACTS_GROUP_SORTBYSTATUS", 
    "DIALOGS_CONTACTS_TITLE", 
    "DIALOGS_CONTACTS_TREE_CLAN", 
    "DIALOGS_CONTACTS_TREE_FRIENDS", 
    "DIALOGS_CONTACTS_TREE_FRIENDSHIP_REQUEST", 
    "DIALOGS_CONTACTS_TREE_IGNORED", 
    "DIALOGS_CONTACTS_TREE_MUTED", 
    "DIALOGS_CREATECHANNEL_BUTTONS_CLOSE", 
    "DIALOGS_CREATECHANNEL_BUTTONS_CREATE", 
    "DIALOGS_CREATECHANNEL_LABELS_AUTONAME", 
    "DIALOGS_CREATECHANNEL_LABELS_FILLPASSWORD", 
    "DIALOGS_CREATECHANNEL_LABELS_NAME", 
    "DIALOGS_CREATECHANNEL_LABELS_PASSWORD", 
    "DIALOGS_CREATECHANNEL_LABELS_RETYPEPASSWORD", 
    "DIALOGS_CREATECHANNEL_LABELS_USEPASSWORD", 
    "DIALOGS_CREATECHANNEL_TITLE", 
    "DIALOGS_EVENTSQUAD_VEHICLE", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLENOTIFY", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLENOTIFYMULTITEAM", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLENOTIFYRANGE", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLES", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLESREQUIRED_DOMINATION_MAX", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLESREQUIRED_DOMINATION_MIN", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLESREQUIRED_STEELHUNTING", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLES_DOMINATION", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLES_STEELHUNTING", 
    "DIALOGS_SEARCHCHANNEL_BUTTONS_CLOSE", 
    "DIALOGS_SEARCHCHANNEL_BUTTONS_JOIN", 
    "DIALOGS_SEARCHCHANNEL_BUTTONS_SEARCH", 
    "DIALOGS_SEARCHCHANNEL_LABELS_RESULT", 
    "DIALOGS_SEARCHCHANNEL_LABELS_SEARCH", 
    "DIALOGS_SEARCHCHANNEL_TITLE", 
    "DIALOGS_SEARCHCONTACT_BUTTONS_ADDTOFRIENDS", 
    "DIALOGS_SEARCHCONTACT_BUTTONS_ADDTOIGNORED", 
    "DIALOGS_SEARCHCONTACT_BUTTONS_CLOSE", 
    "DIALOGS_SEARCHCONTACT_BUTTONS_SEARCH", 
    "DIALOGS_SEARCHCONTACT_BUTTONS_USERINFO", 
    "DIALOGS_SEARCHCONTACT_LABELS_RESULT", 
    "DIALOGS_SEARCHCONTACT_LABELS_SEARCH", 
    "DIALOGS_SEARCHCONTACT_TITLE", 
    "DIALOGS_SERVICECHANNEL_TITLE", 
    "DIALOGS_SIMPLESQUAD_EPICBATTLE_VEHICLERESTRICTION", 
    "DIALOGS_SQUADCHANNEL_HEADERMSG_BATTLEROYALEHINT", 
    "DIALOGS_SQUADCHANNEL_HEADERMSG_EPICBATTLEFORMATIONRESTRICTION", 
    "DIALOGS_SQUADCHANNEL_HEADERMSG_EVENTFORMATIONRESTRICTION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.AwardController.MESSENGER.chat_action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.MESSENGER"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, User Interface

### gui.game_control.AwardController.MESSENGER.chat_error

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.MESSENGER"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, User Interface

### gui.game_control.AwardController.MESSENGER.client_action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.MESSENGER"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.AwardController.MESSENGER.client_error_channel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.MESSENGER"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.AwardController.MESSENGER.client_error_contact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.MESSENGER"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.AwardController.MESSENGER.client_error_limit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.MESSENGER"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.AwardController.MESSENGER.client_error_shared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.MESSENGER"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.AwardController.MESSENGER.command_success

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.MESSENGER"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.AwardController.MESSENGER.currencyUpdateSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, operationName, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.MESSENGER"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Social Features and Communication

### gui.game_control.AwardController.MESSENGER.listview_emptylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.MESSENGER"
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### gui.game_control.AwardController.MESSENGER.personalMissionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.MESSENGER"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.AwardController.MESSENGER.server_error_user_room_creation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.MESSENGER"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.AwardController.MultiTypeServiceChannelHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_needToShowAward", 
    "_showAward"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.MultiTypeServiceChannelHandler._needToShowAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.MultiTypeServiceChannelHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.MultiTypeServiceChannelHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.MultiTypeServiceChannelHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.NO_AWARD_LIST_HONOR_POSTFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

honor

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.OnceOnlyHints

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "ACCOUNT_BUTTON_HINT", 
    "ACHIEVEMENTS_HANGAR_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT_SMALL", 
    "AMMUNITION_FILTER_HINT", 
    "ANIMATED_DOGTAG_HANGAR_HINT", 
    "ANIMATED_DOGTAG_PROFILE_HINT", 
    "BADGE_PAGE_NEW_SUFFIX_BADGE_HINT", 
    "BATTLE_MATTERS_ENTRY_POINT_BUTTON_HINT", 
    "BATTLE_MATTERS_FIGHT_BUTTON_HINT", 
    "BATTLE_ROYALE_DYNAMIC_PLATOON_SUB_MODE_HINT", 
    "BATTLE_SESSION_UP_BUTTON_TOURNAMENT_HINT", 
    "BLUEPRINTS_RESEARCH_BUTTON_HINT", 
    "BLUEPRINTS_RESEARCH_CONVERT_BUTTON_HINT", 
    "BLUEPRINTS_SWITCHBUTTON_HINT", 
    "BLUEPRINTS_TECHTREE_CONVERT_BUTTON_HINT", 
    "BLUEPRINT_SCREEN_CONVERT_FRAGMENT_HINT", 
    "C11N_AUTOPROLONGATION_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_BUTTON_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_BUTTON_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_HINT", 
    "C11N_VEHICLE_LIST_HINT", 
    "COMPARE_MODIFICATIONS_PANEL_HINT", 
    "COMPARE_SPECIALIZATION_BUTTON_HINT", 
    "CREW_BOOKS_MENTORING_LICENSE_HINT", 
    "CREW_BOOKS_POST_PROGRESSION_HINT", 
    "CREW_OPERATION_BTN_HINT", 
    "CUSTOMIZATION_SLOTS_HINT", 
    "DOGTAG_HANGAR_HINT", 
    "DOGTAG_PROFILE_HINT", 
    "EPIC_RESERVES_SLOT_HINT", 
    "FALLOUT_QUESTS_TAB", 
    "FL_SCENARIO_HINT", 
    "FL_SCENARIO_HINT_SMALL", 
    "HANGAR_HAVE_NEW_BADGE_HINT", 
    "HANGAR_HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HANGAR_MANUAL_HINT", 
    "HAVE_NEW_BADGE_HINT", 
    "HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HERO_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "HOLD_SHEET_HINT", 
    "MAPS_TRAINING_NEWBIE_HINT", 
    "MODERNIZED_SETUP_TAB_HINT", 
    "MODE_SELECTOR_WIDGETS_BTN_HINT", 
    "NEW_C11N_SECTION_HINT", 
    "OPT_DEV_DRAG_AND_DROP_HINT", 
    "PAUSE_HINT", 
    "PERSONAL_TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "PLATOON_BTN_HINT", 
    "RESEARCH_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "SESSION_STATS_OPEN_BTN_HINT", 
    "SESSION_STATS_SETTINGS_BTN_HINT", 
    "SHOP_TRADE_IN_HINT", 
    "SOUND_BUTTONEX_HINT", 
    "SUMMARY_CUSTOMIZATION_BUTTON_HINT", 
    "SWITCH_EQUIPMENT_AUXILIARY_LOADOUT_HINT", 
    "SWITCH_EQUIPMENT_ESSENTIALS_LOADOUT_HINT", 
    "TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VDAY_DIFFICULTY_HINT", 
    "VEHICLE_C11N_FILTER_HINT", 
    "VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VEHICLE_PREVIEW_MODULES_BUTTON_HINT", 
    "VEHICLE_PREVIEW_POST_PROGRESSION_BUTTON_HINT", 
    "VEH_COMPARE_CONFIG_HINT", 
    "WOTPLUS_HANGAR_HINT", 
    "WOTPLUS_PROFILE_HINT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.PMAdvancedOperationAwardHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_needToShowAward", 
    "_showAward"
  ], 
  "bases": [
    "gui.game_control.AwardController.MultiTypeServiceChannelHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.PMAdvancedOperationAwardHandler._needToShowAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.PMAdvancedOperationAwardHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.PMAdvancedOperationAwardHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.PMAdvancedOperationAwardHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.PMAdvancedVehicleDetailHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_needToShowAward", 
    "_showAward"
  ], 
  "bases": [
    "gui.game_control.AwardController.MultiTypeServiceChannelHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.AwardController.PMAdvancedVehicleDetailHandler._needToShowAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.PMAdvancedVehicleDetailHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.AwardController.PMAdvancedVehicleDetailHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.PMAdvancedVehicleDetailHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.AwardController.PersonalMissionByAwardListHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getContext", 
    "_getSysMsgTypes", 
    "_needToShowAward"
  ], 
  "bases": [
    "gui.game_control.AwardController.PersonalMissionAutoWindowHandler"
  ]
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.PersonalMissionByAwardListHandler._getContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (uniqueQuestID, completedQuests, completedQuestUniqueIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.PersonalMissionByAwardListHandler"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.PersonalMissionByAwardListHandler._getSysMsgTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.PersonalMissionByAwardListHandler"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.PersonalMissionByAwardListHandler._needToShowAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.PersonalMissionByAwardListHandler"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.PersonalMissionsEvent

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

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.ProgressiveItemsRewardHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ProgressiveItemsRewardHandler__limitedUIController", 
    "_ProgressiveItemsRewardHandler__show", 
    "_gui", 
    "_hangarSpace", 
    "_itemsCache", 
    "_showAward", 
    "fini"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.AwardController.ProgressiveItemsRewardHandler._ProgressiveItemsRewardHandler__show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.ProgressiveItemsRewardHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.AwardController.ProgressiveItemsRewardHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.ProgressiveItemsRewardHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.AwardController.ProgressiveItemsRewardHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.ProgressiveItemsRewardHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.AwardController.ProgressiveRewardHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_showAward"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.AwardController.ProgressiveRewardHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.ProgressiveRewardHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### gui.game_control.AwardController.PurchaseHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_PurchaseHandler__purchaseCache", 
    "_PurchaseHandler__tryToShowAwards", 
    "_showAward"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.game_control.AwardController.PurchaseHandler._PurchaseHandler__tryToShowAwards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.PurchaseHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.game_control.AwardController.PurchaseHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.PurchaseHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Store and Purchases

### gui.game_control.AwardController.RANKED_YEAR_POSITION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rankedYearPosition

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.game_control.AwardController.SOUND

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "ALT_VOICES", 
    "AMBIENT", 
    "ARTY_SHOT_ALERT_SOUND", 
    "BASS_BOOST", 
    "CAPTURE_DEVICES", 
    "DETECTION_ALERT_SOUND", 
    "EFFECTS", 
    "GAME_EVENT_AMBIENT", 
    "GAME_EVENT_EFFECTS", 
    "GAME_EVENT_GUI", 
    "GAME_EVENT_MUSIC", 
    "GAME_EVENT_VEHICLES", 
    "GAME_EVENT_VOICE", 
    "GUI", 
    "LOW_QUALITY", 
    "MASTER", 
    "MASTER_TOGGLE", 
    "MUSIC", 
    "MUSIC_HANGAR", 
    "NATIONS_VOICES", 
    "NIGHT_MODE", 
    "PHYSICS_QUALITY", 
    "SOUND_DEVICE", 
    "SOUND_QUALITY", 
    "SOUND_QUALITY_VISIBLE", 
    "SOUND_SPEAKERS", 
    "SUBTITLES", 
    "VEHICLES", 
    "VOICE_NOTIFICATION", 
    "VOIP_ENABLE", 
    "VOIP_ENABLE_CHANNEL", 
    "VOIP_MASTER", 
    "VOIP_MASTER_FADE", 
    "VOIP_MIC", 
    "VOIP_SUPPORTED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### gui.game_control.AwardController.SPEAKERS_CONFIG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AUTO_DETECTION", 
    "RANGE", 
    "SPEAKER_SETUP_2_0", 
    "SPEAKER_SETUP_5_1", 
    "SPEAKER_SETUP_7_1"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.AwardController.SeniorityAwardsWindowHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_SeniorityAwardsWindowHandler__getCategory", 
    "_SeniorityAwardsWindowHandler__onQuestsReceived", 
    "_SeniorityAwardsWindowHandler__onSAConfigReady", 
    "_SeniorityAwardsWindowHandler__update", 
    "_needToShowAward", 
    "_showAward", 
    "eventsCache", 
    "fini", 
    "seniorityAwardCtrl"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.game_control.AwardController.SeniorityAwardsWindowHandler._SeniorityAwardsWindowHandler__getCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.SeniorityAwardsWindowHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.game_control.AwardController.SeniorityAwardsWindowHandler._SeniorityAwardsWindowHandler__onQuestsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.SeniorityAwardsWindowHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### gui.game_control.AwardController.SeniorityAwardsWindowHandler._SeniorityAwardsWindowHandler__onSAConfigReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.SeniorityAwardsWindowHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Resources and Configuration

### gui.game_control.AwardController.SeniorityAwardsWindowHandler._SeniorityAwardsWindowHandler__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.SeniorityAwardsWindowHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.game_control.AwardController.SeniorityAwardsWindowHandler._needToShowAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.SeniorityAwardsWindowHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.game_control.AwardController.SeniorityAwardsWindowHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.SeniorityAwardsWindowHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.game_control.AwardController.SeniorityAwardsWindowHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.SeniorityAwardsWindowHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.game_control.AwardController.SoundDeviceHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_SoundDeviceHandler__callback", 
    "_needToShowAward", 
    "_showAward", 
    "settingsCore", 
    "soundsCtrl", 
    "start"
  ], 
  "bases": [
    "gui.game_control.AwardController.AwardHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Events and Handlers, User Interface

### gui.game_control.AwardController.SoundDeviceHandler._SoundDeviceHandler__callback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.SoundDeviceHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Sound and Audio, Client-Server Communication

### gui.game_control.AwardController.SoundDeviceHandler._needToShowAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.SoundDeviceHandler"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Events and Handlers, User Interface

### gui.game_control.AwardController.SoundDeviceHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.SoundDeviceHandler"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Events and Handlers, User Interface

### gui.game_control.AwardController.SoundDeviceHandler.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.SoundDeviceHandler"
}

**Additional Topics:** Equipment and Consumables, Sound and Audio, Events and Handlers, User Interface

### gui.game_control.AwardController.TelecomHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_TelecomHandler__getVehileDesrs", 
    "_showAward"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.TelecomHandler._TelecomHandler__getVehileDesrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.TelecomHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.TelecomHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.TelecomHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.TelecomReceivedInvoiceFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_TelecomReceivedInvoiceFormatter__itemsCache", 
    "_TelecomReceivedInvoiceFormatter__lobbyContext", 
    "_addProviderToRes", 
    "_formatData", 
    "_getMessageContext", 
    "_getMessageTemplateKey", 
    "_getProvider", 
    "_getVehicles", 
    "_isValidCD", 
    "invoiceHasBrotherhood", 
    "invoiceHasCrew"
  ], 
  "bases": [
    "messenger.formatters.service_channel.InvoiceReceivedFormatter"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### gui.game_control.AwardController.TelecomReceivedInvoiceFormatter._addProviderToRes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (res, provider)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.TelecomReceivedInvoiceFormatter"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### gui.game_control.AwardController.TelecomReceivedInvoiceFormatter._formatData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, assetType, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.TelecomReceivedInvoiceFormatter"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### gui.game_control.AwardController.TelecomReceivedInvoiceFormatter._getMessageContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, vehicleNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.TelecomReceivedInvoiceFormatter"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.AwardController.TelecomReceivedInvoiceFormatter._getMessageTemplateKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.TelecomReceivedInvoiceFormatter"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### gui.game_control.AwardController.TelecomReceivedInvoiceFormatter._getProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.TelecomReceivedInvoiceFormatter"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### gui.game_control.AwardController.TelecomReceivedInvoiceFormatter._getVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.TelecomReceivedInvoiceFormatter"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Vehicles

### gui.game_control.AwardController.TelecomReceivedInvoiceFormatter._isValidCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.TelecomReceivedInvoiceFormatter"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### gui.game_control.AwardController.TelecomReceivedInvoiceFormatter.invoiceHasBrotherhood

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.TelecomReceivedInvoiceFormatter"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface

### gui.game_control.AwardController.TelecomReceivedInvoiceFormatter.invoiceHasCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.TelecomReceivedInvoiceFormatter"
}

**Additional Topics:** Sound and Audio, Crew and Skills, Equipment and Consumables, User Interface

### gui.game_control.AwardController.VIEW_ALIAS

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

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.AwardController.ViewLifecycleWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ViewLifecycleWatcher__onViewCreated", 
    "_ViewLifecycleWatcher__onViewDisposed", 
    "_ViewLifecycleWatcher__onViewLoaded", 
    "_ViewLifecycleWatcher__onViewLoading", 
    "_ViewLifecycleWatcher__subscribeOnViewEvents", 
    "_ViewLifecycleWatcher__unsubscribeFromViewEvents", 
    "monitoredViewKeys", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.AwardController.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.ViewLifecycleWatcher"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.AwardController.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewDisposed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.ViewLifecycleWatcher"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.AwardController.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.ViewLifecycleWatcher"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.AwardController.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.ViewLifecycleWatcher"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.AwardController.ViewLifecycleWatcher._ViewLifecycleWatcher__subscribeOnViewEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.ViewLifecycleWatcher"
}

**Additional Topics:** Events and Handlers, User Interface, Equipment and Consumables

### gui.game_control.AwardController.ViewLifecycleWatcher._ViewLifecycleWatcher__unsubscribeFromViewEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.ViewLifecycleWatcher"
}

**Additional Topics:** Events and Handlers, User Interface, Equipment and Consumables

### gui.game_control.AwardController.ViewLifecycleWatcher.monitoredViewKeys

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.AwardController.ViewLifecycleWatcher"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.AwardController.ViewLifecycleWatcher.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, containerManager, handlers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.ViewLifecycleWatcher"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.AwardController.ViewLifecycleWatcher.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.ViewLifecycleWatcher"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.AwardController.WinbackQuestHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_MAX_COUNT_BONUSES", 
    "_WinbackQuestHandler__goodiesCache", 
    "_WinbackQuestHandler__systemMessages", 
    "_calculateMainBonuses", 
    "_filterQuests", 
    "_getDiscounts", 
    "_getMainBonusesList", 
    "_showAward", 
    "_splitBonuses"
  ], 
  "bases": [
    "gui.game_control.AwardController.DailyQuestHandlerBase"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.WinbackQuestHandler._calculateMainBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.WinbackQuestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.WinbackQuestHandler._filterQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.WinbackQuestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.WinbackQuestHandler._getDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.WinbackQuestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.WinbackQuestHandler._getMainBonusesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.WinbackQuestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.WinbackQuestHandler._showAward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.WinbackQuestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController.WinbackQuestHandler._splitBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.WinbackQuestHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.game_control.AwardController._NonOverlappingViewsLifecycleHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_NonOverlappingViewsLifecycleHandler__NON_OVERLAPPING_VIEWS", 
    "onViewCreated", 
    "onViewDestroyed"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.game_control.AwardController._NonOverlappingViewsLifecycleHandler.onViewCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController._NonOverlappingViewsLifecycleHandler"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### gui.game_control.AwardController._NonOverlappingViewsLifecycleHandler.onViewDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController._NonOverlappingViewsLifecycleHandler"
}

**Additional Topics:** User Interface, Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.game_control.AwardController._POPUP_RECORDS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

popUpRecords

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.chain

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.chain"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.AwardController.chain"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.defaultEventMethod

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.AwardController.get3DStyleProgressToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seasonID, chapter, progressLevel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_control.AwardController.getFragmentType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ifragmentCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.getIdxFromQuestID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (questID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.game_control.AwardController.getMergedBonusesFromDicts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusesList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.getProgressiveRewardBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.game_control.AwardController.hasVehiclePrestige

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.AwardController.isPopupsWindowsOpenDisabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Platform and System Integration

### gui.game_control.AwardController.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.needShowPrestigeMilestonesRewardWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehCD, level)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.game_control.AwardController.openRewardScreens

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.game_control.AwardController.partial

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.AwardController.pushGFNotification

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.AwardController.showBattlePassVehicleAwardWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Vehicles

### gui.game_control.AwardController.showCollector20RewardWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.game_control.AwardController.showDedicationRewardWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.game_control.AwardController.showMultiAwardWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.AwardController.showPenaltyWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_control.AwardController.showProgressiveItemsRewardWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.game_control.AwardController.showProgressiveRewardAwardWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.game_control.AwardController.showRankedYearAwardWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.game_control.AwardController.showRankedYearLBAwardWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.game_control.AwardController.showWarningWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Logging and Diagnostics

### gui.game_control.AwardController.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.game_control.AwardController.ISeniorityAwardsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.AwardController.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.AwardController.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISeniorityAwardsController.config (Runtime property descriptor)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.AwardController.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.AwardController.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.AwardController.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.AwardController.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.AwardController.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.AwardController.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.AwardController.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- gui.game_control.AwardController.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.game_control.AwardController.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- gui.game_control.AwardController.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.game_control.AwardController.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.game_control.AwardController.OrderedDict - **DECLARES_METHOD** -> gui.game_control.AwardController.OrderedDict.keys (Runtime class dictionary)
- gui.game_control.AwardController.OrderedDict - **DECLARES_METHOD** -> gui.game_control.AwardController.OrderedDict.iteritems (Runtime class dictionary)
- gui.game_control.AwardController.OrderedDict - **DECLARES_METHOD** -> gui.game_control.AwardController.OrderedDict.update (Runtime class dictionary)
- gui.game_control.AwardController.OrderedDict - **DECLARES_METHOD** -> gui.game_control.AwardController.OrderedDict.pop (Runtime class dictionary)
- gui.game_control.AwardController.OrderedDict - **DECLARES_METHOD** -> gui.game_control.AwardController.OrderedDict.move_to_end (Runtime class dictionary)
- gui.game_control.AwardController.OrderedDict - **DECLARES_METHOD** -> gui.game_control.AwardController.OrderedDict.popitem (Runtime class dictionary)
- gui.game_control.AwardController.OrderedDict - **DECLARES_METHOD** -> gui.game_control.AwardController.OrderedDict.copy (Runtime class dictionary)
- gui.game_control.AwardController.OrderedDict - **DECLARES_METHOD** -> gui.game_control.AwardController.OrderedDict.iterkeys (Runtime class dictionary)
- gui.game_control.AwardController.OrderedDict - **DECLARES_METHOD** -> gui.game_control.AwardController.OrderedDict.fromkeys (Runtime class dictionary)
- gui.game_control.AwardController.OrderedDict - **DECLARES_METHOD** -> gui.game_control.AwardController.OrderedDict.setdefault (Runtime class dictionary)
- gui.game_control.AwardController.OrderedDict - **DECLARES_METHOD** -> gui.game_control.AwardController.OrderedDict.items (Runtime class dictionary)
- gui.game_control.AwardController.OrderedDict - **DECLARES_METHOD** -> gui.game_control.AwardController.OrderedDict.clear (Runtime class dictionary)
- gui.game_control.AwardController.OrderedDict - **DECLARES_METHOD** -> gui.game_control.AwardController.OrderedDict.values (Runtime class dictionary)
- gui.game_control.AwardController.OrderedDict - **DECLARES_METHOD** -> gui.game_control.AwardController.OrderedDict.itervalues (Runtime class dictionary)
- gui.game_control.AwardController.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController.chain - **DECLARES_METHOD** -> gui.game_control.AwardController.chain.from_iterable (Runtime class dictionary)
- gui.game_control.AwardController.chain - **DECLARES_METHOD** -> gui.game_control.AwardController.chain.next (Runtime class dictionary)
- gui.game_control.AwardController - **IMPORTS** -> functools (Runtime module namespace reference)
- gui.game_control.AwardController.OnceOnlyHints - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.AwardController.Collector20RewardHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.Collector20RewardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.Collector20RewardHandler._Collector20RewardHandler__showCollector20RewardWindow (Runtime class dictionary)
- gui.game_control.AwardController.Collector20RewardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.Collector20RewardHandler._Collector20RewardHandler__isBuyVehicleViewLoaded (Runtime class dictionary)
- gui.game_control.AwardController.Collector20RewardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.Collector20RewardHandler._needToShowAward (Runtime class dictionary)
- gui.game_control.AwardController.Collector20RewardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.Collector20RewardHandler.fini (Runtime class dictionary)
- gui.game_control.AwardController.Collector20RewardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.Collector20RewardHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.Collector20RewardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.Collector20RewardHandler._Collector20RewardHandler__clear (Runtime class dictionary)
- gui.game_control.AwardController.Collector20RewardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.Collector20RewardHandler._Collector20RewardHandler__setAwards (Runtime class dictionary)
- gui.game_control.AwardController.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController.ProgressiveRewardHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.ProgressiveRewardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.ProgressiveRewardHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.PMAdvancedOperationAwardHandler - **INHERITS** -> gui.game_control.AwardController.MultiTypeServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.PMAdvancedOperationAwardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PMAdvancedOperationAwardHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.PMAdvancedOperationAwardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PMAdvancedOperationAwardHandler._needToShowAward (Runtime class dictionary)
- gui.game_control.AwardController.MultiTypeServiceChannelHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.MultiTypeServiceChannelHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.MultiTypeServiceChannelHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.MultiTypeServiceChannelHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.MultiTypeServiceChannelHandler._needToShowAward (Runtime class dictionary)
- gui.game_control.AwardController - **EXPOSES_RUNTIME_INSTANCE** -> blueprints.BlueprintTypes.BlueprintTypes (Instance found in module global namespace)
- gui.game_control.AwardController.BadgesInvoiceHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.BadgesInvoiceHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.BadgesInvoiceHandler._showWindow (Runtime class dictionary)
- gui.game_control.AwardController.BadgesInvoiceHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.BadgesInvoiceHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getGroups (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IEventsCache.prefetcher (Runtime property descriptor)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.fini (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IEventsCache.questsProgress (Runtime property descriptor)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getCompensation (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IEventsCache.isStarted (Runtime property descriptor)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.start (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getQuests (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IEventsCache.waitForSync (Runtime property descriptor)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.stop (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.init (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.clear (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getRentAction (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getEvents (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getActions (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.update (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getItemAction (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.game_control.AwardController.IEventsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.game_control.AwardController.PurchaseHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.PurchaseHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PurchaseHandler._PurchaseHandler__tryToShowAwards (Runtime class dictionary)
- gui.game_control.AwardController.PurchaseHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PurchaseHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.ProgressiveItemsRewardHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.ProgressiveItemsRewardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.ProgressiveItemsRewardHandler._ProgressiveItemsRewardHandler__show (Runtime class dictionary)
- gui.game_control.AwardController.ProgressiveItemsRewardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.ProgressiveItemsRewardHandler.fini (Runtime class dictionary)
- gui.game_control.AwardController.ProgressiveItemsRewardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.ProgressiveItemsRewardHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.BattlePassCapHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.BattlePassCapHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.BattlePassCapHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.SoundDeviceHandler - **INHERITS** -> gui.game_control.AwardController.AwardHandler (Runtime class __bases__)
- gui.game_control.AwardController.SoundDeviceHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.SoundDeviceHandler._SoundDeviceHandler__callback (Runtime class dictionary)
- gui.game_control.AwardController.SoundDeviceHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.SoundDeviceHandler.start (Runtime class dictionary)
- gui.game_control.AwardController.SoundDeviceHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.SoundDeviceHandler._needToShowAward (Runtime class dictionary)
- gui.game_control.AwardController.SoundDeviceHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.SoundDeviceHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController - **IMPORTS** -> wg_async (Runtime module namespace reference)
- gui.game_control.AwardController.AwardController - **INHERITS** -> skeletons.gui.game_control.IAwardController (Runtime class __bases__)
- gui.game_control.AwardController.AwardController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.game_control.AwardController.AwardController - **DECLARES_METHOD** -> gui.game_control.AwardController.AwardController.onPlayerStateChanged (Runtime class dictionary)
- gui.game_control.AwardController.AwardController - **DECLARES_METHOD** -> gui.game_control.AwardController.AwardController.postponeOrCall (Runtime class dictionary)
- gui.game_control.AwardController.AwardController - **DECLARES_METHOD** -> gui.game_control.AwardController.AwardController.fini (Runtime class dictionary)
- gui.game_control.AwardController.AwardController - **DECLARES_METHOD** -> gui.game_control.AwardController.AwardController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.AwardController.AwardController - **DECLARES_METHOD** -> gui.game_control.AwardController.AwardController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.AwardController.AwardController - **DECLARES_METHOD** -> gui.game_control.AwardController.AwardController.onConnected (Runtime class dictionary)
- gui.game_control.AwardController.AwardController - **DECLARES_METHOD** -> gui.game_control.AwardController.AwardController.onLobbyInited (Runtime class dictionary)
- gui.game_control.AwardController.AwardController - **DECLARES_METHOD** -> gui.game_control.AwardController.AwardController.onSettingsChanged (Runtime class dictionary)
- gui.game_control.AwardController.AwardController - **DECLARES_METHOD** -> gui.game_control.AwardController.AwardController._AwardController__postponeAwards (Runtime class dictionary)
- gui.game_control.AwardController.AwardController - **DECLARES_METHOD** -> gui.game_control.AwardController.AwardController.handlePostponed (Runtime class dictionary)
- gui.game_control.AwardController.AwardController - **DECLARES_METHOD** -> gui.game_control.AwardController.AwardController.canShow (Runtime class dictionary)
- gui.game_control.AwardController.AwardController - **DECLARES_METHOD** -> gui.game_control.AwardController.AwardController.init (Runtime class dictionary)
- gui.game_control.AwardController.AwardController - **DECLARES_METHOD** -> gui.game_control.AwardController.AwardController.onUnitFlagsChanged (Runtime class dictionary)
- gui.game_control.AwardController.AwardController - **DECLARES_METHOD** -> gui.game_control.AwardController.AwardController.onDisconnected (Runtime class dictionary)
- gui.game_control.AwardController.AwardController - **DECLARES_METHOD** -> gui.game_control.AwardController.AwardController.onDequeued (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.getNotifications (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.setManualData (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings._getValue (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.setCounters (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.getFavorites (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.clearCache (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.getCounters (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.setNotifications (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings._readSection (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings._readUserSection (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.getFilter (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.setSettings (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.rebindKey (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.convert (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.getSettings (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.setFavorites (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.setFilter (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.getManualData (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings._setValue (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettings - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.game_control.AwardController - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.game_control.AwardController.BattleQuestsAutoWindowHandler - **INHERITS** -> gui.game_control.AwardController.MultiTypeServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.BattleQuestsAutoWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.BattleQuestsAutoWindowHandler._showWindow (Runtime class dictionary)
- gui.game_control.AwardController.BattleQuestsAutoWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.BattleQuestsAutoWindowHandler._BattleQuestsAutoWindowHandler__questShowOrderKey (Runtime class dictionary)
- gui.game_control.AwardController.BattleQuestsAutoWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.BattleQuestsAutoWindowHandler._getSysMsgTypes (Runtime class dictionary)
- gui.game_control.AwardController.BattleQuestsAutoWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.BattleQuestsAutoWindowHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.BattleQuestsAutoWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.BattleQuestsAutoWindowHandler._getContext (Runtime class dictionary)
- gui.game_control.AwardController.BattleQuestsAutoWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.BattleQuestsAutoWindowHandler._isAppropriate (Runtime class dictionary)
- gui.game_control.AwardController.PersonalMissionByAwardListHandler - **INHERITS** -> gui.game_control.AwardController.PersonalMissionAutoWindowHandler (Runtime class __bases__)
- gui.game_control.AwardController.PersonalMissionByAwardListHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PersonalMissionByAwardListHandler._getSysMsgTypes (Runtime class dictionary)
- gui.game_control.AwardController.PersonalMissionByAwardListHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PersonalMissionByAwardListHandler._getContext (Runtime class dictionary)
- gui.game_control.AwardController.PersonalMissionByAwardListHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PersonalMissionByAwardListHandler._needToShowAward (Runtime class dictionary)
- gui.game_control.AwardController.WinbackQuestHandler - **INHERITS** -> gui.game_control.AwardController.DailyQuestHandlerBase (Runtime class __bases__)
- gui.game_control.AwardController.WinbackQuestHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.WinbackQuestHandler._getDiscounts (Runtime class dictionary)
- gui.game_control.AwardController.WinbackQuestHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.WinbackQuestHandler._calculateMainBonuses (Runtime class dictionary)
- gui.game_control.AwardController.WinbackQuestHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.WinbackQuestHandler._getMainBonusesList (Runtime class dictionary)
- gui.game_control.AwardController.WinbackQuestHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.WinbackQuestHandler._filterQuests (Runtime class dictionary)
- gui.game_control.AwardController.WinbackQuestHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.WinbackQuestHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.WinbackQuestHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.WinbackQuestHandler._splitBonuses (Runtime class dictionary)
- gui.game_control.AwardController - **IMPORTS** -> personal_missions (Runtime module namespace reference)
- gui.game_control.AwardController - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.game_control.AwardController.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.game_control.AwardController.ChallengesAchievesFormatter - **INHERITS** -> messenger.formatters.service_channel.QuestAchievesFormatter (Runtime class __bases__)
- gui.game_control.AwardController.ChallengesAchievesFormatter - **DECLARES_METHOD** -> gui.game_control.AwardController.ChallengesAchievesFormatter._processTokens (Runtime class dictionary)
- gui.game_control.AwardController - **IMPORTS** -> gui.ranked_battles.ranked_helpers (Runtime module namespace reference)
- gui.game_control.AwardController - **IMPORTS** -> gui.server_events.events_dispatcher (Runtime module namespace reference)
- gui.game_control.AwardController.BattlePassRewardHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.BattlePassRewardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.BattlePassRewardHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.SPEAKERS_CONFIG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController - **IMPORTS** -> gui.awards.event_dispatcher (Runtime module namespace reference)
- gui.game_control.AwardController.PersonalMissionsEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.game_control.AwardController - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.game_control.AwardController - **IMPORTS** -> ArenaType (Runtime module namespace reference)
- gui.game_control.AwardController.PMAdvancedVehicleDetailHandler - **INHERITS** -> gui.game_control.AwardController.MultiTypeServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.PMAdvancedVehicleDetailHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PMAdvancedVehicleDetailHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.PMAdvancedVehicleDetailHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PMAdvancedVehicleDetailHandler._needToShowAward (Runtime class dictionary)
- gui.game_control.AwardController.SOUND - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.AwardController - **IMPORTS** -> gui.server_events.recruit_helper (Runtime module namespace reference)
- gui.game_control.AwardController.TelecomReceivedInvoiceFormatter - **INHERITS** -> messenger.formatters.service_channel.InvoiceReceivedFormatter (Runtime class __bases__)
- gui.game_control.AwardController.TelecomReceivedInvoiceFormatter - **DECLARES_METHOD** -> gui.game_control.AwardController.TelecomReceivedInvoiceFormatter._isValidCD (Runtime class dictionary)
- gui.game_control.AwardController.TelecomReceivedInvoiceFormatter - **DECLARES_METHOD** -> gui.game_control.AwardController.TelecomReceivedInvoiceFormatter._getMessageContext (Runtime class dictionary)
- gui.game_control.AwardController.TelecomReceivedInvoiceFormatter - **DECLARES_METHOD** -> gui.game_control.AwardController.TelecomReceivedInvoiceFormatter._getVehicles (Runtime class dictionary)
- gui.game_control.AwardController.TelecomReceivedInvoiceFormatter - **DECLARES_METHOD** -> gui.game_control.AwardController.TelecomReceivedInvoiceFormatter.invoiceHasBrotherhood (Runtime class dictionary)
- gui.game_control.AwardController.TelecomReceivedInvoiceFormatter - **DECLARES_METHOD** -> gui.game_control.AwardController.TelecomReceivedInvoiceFormatter._getMessageTemplateKey (Runtime class dictionary)
- gui.game_control.AwardController.TelecomReceivedInvoiceFormatter - **DECLARES_METHOD** -> gui.game_control.AwardController.TelecomReceivedInvoiceFormatter._formatData (Runtime class dictionary)
- gui.game_control.AwardController.TelecomReceivedInvoiceFormatter - **DECLARES_METHOD** -> gui.game_control.AwardController.TelecomReceivedInvoiceFormatter._getProvider (Runtime class dictionary)
- gui.game_control.AwardController.TelecomReceivedInvoiceFormatter - **DECLARES_METHOD** -> gui.game_control.AwardController.TelecomReceivedInvoiceFormatter.invoiceHasCrew (Runtime class dictionary)
- gui.game_control.AwardController.TelecomReceivedInvoiceFormatter - **DECLARES_METHOD** -> gui.game_control.AwardController.TelecomReceivedInvoiceFormatter._addProviderToRes (Runtime class dictionary)
- gui.game_control.AwardController.TelecomHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.TelecomHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.TelecomHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.TelecomHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.TelecomHandler._TelecomHandler__getVehileDesrs (Runtime class dictionary)
- gui.game_control.AwardController._NonOverlappingViewsLifecycleHandler - **INHERITS** -> gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler (Runtime class __bases__)
- gui.game_control.AwardController._NonOverlappingViewsLifecycleHandler - **DECLARES_METHOD** -> gui.game_control.AwardController._NonOverlappingViewsLifecycleHandler.onViewCreated (Runtime class dictionary)
- gui.game_control.AwardController._NonOverlappingViewsLifecycleHandler - **DECLARES_METHOD** -> gui.game_control.AwardController._NonOverlappingViewsLifecycleHandler.onViewDestroyed (Runtime class dictionary)
- gui.game_control.AwardController.MESSENGER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController.MESSENGER - **DECLARES_METHOD** -> gui.game_control.AwardController.MESSENGER.client_action (Runtime class dictionary)
- gui.game_control.AwardController.MESSENGER - **DECLARES_METHOD** -> gui.game_control.AwardController.MESSENGER.client_error_limit (Runtime class dictionary)
- gui.game_control.AwardController.MESSENGER - **DECLARES_METHOD** -> gui.game_control.AwardController.MESSENGER.client_error_shared (Runtime class dictionary)
- gui.game_control.AwardController.MESSENGER - **DECLARES_METHOD** -> gui.game_control.AwardController.MESSENGER.chat_action (Runtime class dictionary)
- gui.game_control.AwardController.MESSENGER - **DECLARES_METHOD** -> gui.game_control.AwardController.MESSENGER.personalMissionText (Runtime class dictionary)
- gui.game_control.AwardController.MESSENGER - **DECLARES_METHOD** -> gui.game_control.AwardController.MESSENGER.chat_error (Runtime class dictionary)
- gui.game_control.AwardController.MESSENGER - **DECLARES_METHOD** -> gui.game_control.AwardController.MESSENGER.server_error_user_room_creation (Runtime class dictionary)
- gui.game_control.AwardController.MESSENGER - **DECLARES_METHOD** -> gui.game_control.AwardController.MESSENGER.client_error_contact (Runtime class dictionary)
- gui.game_control.AwardController.MESSENGER - **DECLARES_METHOD** -> gui.game_control.AwardController.MESSENGER.currencyUpdateSelect (Runtime class dictionary)
- gui.game_control.AwardController.MESSENGER - **DECLARES_METHOD** -> gui.game_control.AwardController.MESSENGER.client_error_channel (Runtime class dictionary)
- gui.game_control.AwardController.MESSENGER - **DECLARES_METHOD** -> gui.game_control.AwardController.MESSENGER.command_success (Runtime class dictionary)
- gui.game_control.AwardController.MESSENGER - **DECLARES_METHOD** -> gui.game_control.AwardController.MESSENGER.listview_emptylist (Runtime class dictionary)
- gui.game_control.AwardController.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController.ISystemMessages - **DECLARES_METHOD** -> gui.game_control.AwardController.ISystemMessages.init (Runtime class dictionary)
- gui.game_control.AwardController.ISystemMessages - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISystemMessages.proto (Runtime property descriptor)
- gui.game_control.AwardController.ISystemMessages - **DECLARES_METHOD** -> gui.game_control.AwardController.ISystemMessages.destroy (Runtime class dictionary)
- gui.game_control.AwardController.ISystemMessages - **DECLARES_METHOD** -> gui.game_control.AwardController.ISystemMessages.pushMessage (Runtime class dictionary)
- gui.game_control.AwardController.ISystemMessages - **DECLARES_METHOD** -> gui.game_control.AwardController.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- gui.game_control.AwardController.ViewLifecycleWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.game_control.AwardController.ViewLifecycleWatcher.start (Runtime class dictionary)
- gui.game_control.AwardController.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.game_control.AwardController.ViewLifecycleWatcher._ViewLifecycleWatcher__subscribeOnViewEvents (Runtime class dictionary)
- gui.game_control.AwardController.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.game_control.AwardController.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewLoading (Runtime class dictionary)
- gui.game_control.AwardController.ViewLifecycleWatcher - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ViewLifecycleWatcher.monitoredViewKeys (Runtime property descriptor)
- gui.game_control.AwardController.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.game_control.AwardController.ViewLifecycleWatcher.stop (Runtime class dictionary)
- gui.game_control.AwardController.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.game_control.AwardController.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewLoaded (Runtime class dictionary)
- gui.game_control.AwardController.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.game_control.AwardController.ViewLifecycleWatcher._ViewLifecycleWatcher__unsubscribeFromViewEvents (Runtime class dictionary)
- gui.game_control.AwardController.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.game_control.AwardController.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewCreated (Runtime class dictionary)
- gui.game_control.AwardController.ViewLifecycleWatcher - **DECLARES_METHOD** -> gui.game_control.AwardController.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewDisposed (Runtime class dictionary)
- gui.game_control.AwardController.CrewBooksQuestHandler - **INHERITS** -> gui.game_control.AwardController.MultiTypeServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.CrewBooksQuestHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.CrewBooksQuestHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.CrewBooksQuestHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.CrewBooksQuestHandler._needToShowAward (Runtime class dictionary)
- gui.game_control.AwardController.BattlePassStyleReceivedHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.BattlePassStyleReceivedHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.BattlePassStyleReceivedHandler.fini (Runtime class dictionary)
- gui.game_control.AwardController.BattlePassStyleReceivedHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.BattlePassStyleReceivedHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.BattlePassStyleReceivedHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.BattlePassStyleReceivedHandler._BattlePassStyleReceivedHandler__showAward (Runtime class dictionary)
- gui.game_control.AwardController.EmailConfirmationQuestHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.EmailConfirmationQuestHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.EmailConfirmationQuestHandler.fini (Runtime class dictionary)
- gui.game_control.AwardController.EmailConfirmationQuestHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.EmailConfirmationQuestHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.EmailConfirmationQuestHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.EmailConfirmationQuestHandler._needToShowAward (Runtime class dictionary)
- gui.game_control.AwardController.SeniorityAwardsWindowHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.SeniorityAwardsWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.SeniorityAwardsWindowHandler._SeniorityAwardsWindowHandler__getCategory (Runtime class dictionary)
- gui.game_control.AwardController.SeniorityAwardsWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.SeniorityAwardsWindowHandler._SeniorityAwardsWindowHandler__update (Runtime class dictionary)
- gui.game_control.AwardController.SeniorityAwardsWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.SeniorityAwardsWindowHandler._needToShowAward (Runtime class dictionary)
- gui.game_control.AwardController.SeniorityAwardsWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.SeniorityAwardsWindowHandler._SeniorityAwardsWindowHandler__onQuestsReceived (Runtime class dictionary)
- gui.game_control.AwardController.SeniorityAwardsWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.SeniorityAwardsWindowHandler.fini (Runtime class dictionary)
- gui.game_control.AwardController.SeniorityAwardsWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.SeniorityAwardsWindowHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.SeniorityAwardsWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.SeniorityAwardsWindowHandler._SeniorityAwardsWindowHandler__onSAConfigReady (Runtime class dictionary)
- gui.game_control.AwardController - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.game_control.AwardController.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.AwardController.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.AwardController.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.AwardController.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.AwardController.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.AwardController.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.AwardController.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.AwardController.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IHangarSpace.space (Runtime property descriptor)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.AwardController.IHangarSpace.init (Runtime class dictionary)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.AwardController.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.AwardController.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.AwardController.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.AwardController.IHangarSpace.destroy (Runtime class dictionary)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.AwardController.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IHangarSpace.isPremium (Runtime property descriptor)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.AwardController.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IHangarSpace.spaceID (Runtime property descriptor)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IHangarSpace.spacePath (Runtime property descriptor)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.AwardController.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.AwardController.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.AwardController.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.AwardController.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.AwardController.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IHangarSpace.inited (Runtime property descriptor)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.game_control.AwardController.IHangarSpace - **DECLARES_METHOD** -> gui.game_control.AwardController.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.game_control.AwardController.DailyQuestHandler - **INHERITS** -> gui.game_control.AwardController.DailyQuestHandlerBase (Runtime class __bases__)
- gui.game_control.AwardController.DailyQuestHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.DailyQuestHandler._filterQuests (Runtime class dictionary)
- gui.game_control.AwardController.DailyQuestHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.DailyQuestHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.game_control.AwardController.GoodiesBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.game_control.AwardController.GoodiesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.GoodiesBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- gui.game_control.AwardController.GoodiesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.GoodiesBonus.format (Runtime class dictionary)
- gui.game_control.AwardController.GoodiesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.GoodiesBonus.wrapToItemsPack (Runtime class dictionary)
- gui.game_control.AwardController.GoodiesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.GoodiesBonus.hasIconFormat (Runtime class dictionary)
- gui.game_control.AwardController.GoodiesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.GoodiesBonus.formattedList (Runtime class dictionary)
- gui.game_control.AwardController.GoodiesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.GoodiesBonus.getRecertificationForms (Runtime class dictionary)
- gui.game_control.AwardController.GoodiesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.GoodiesBonus.getMentoringLicenses (Runtime class dictionary)
- gui.game_control.AwardController.GoodiesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.GoodiesBonus._GoodiesBonus__itemTooltip (Runtime class dictionary)
- gui.game_control.AwardController.GoodiesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.GoodiesBonus._GoodiesBonus__makeBoosterVO (Runtime class dictionary)
- gui.game_control.AwardController.GoodiesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.GoodiesBonus.getBoosters (Runtime class dictionary)
- gui.game_control.AwardController.GoodiesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.GoodiesBonus.getDemountKits (Runtime class dictionary)
- gui.game_control.AwardController.GoodiesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.GoodiesBonus.getList (Runtime class dictionary)
- gui.game_control.AwardController.GoodiesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.GoodiesBonus._getWrappedBonusList (Runtime class dictionary)
- gui.game_control.AwardController.GoodiesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.GoodiesBonus.getDiscounts (Runtime class dictionary)
- gui.game_control.AwardController.GoodiesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.GoodiesBonus._GoodiesBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.game_control.AwardController.GoodiesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.GoodiesBonus._getGoodies (Runtime class dictionary)
- gui.game_control.AwardController.LootCongratsTypes - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.game_control.AwardController.LootCongratsTypes - **DECLARES_METHOD** -> gui.game_control.AwardController.LootCongratsTypes._initialize (Runtime class dictionary)
- gui.game_control.AwardController.MarkByQuestHandler - **INHERITS** -> gui.game_control.AwardController.MultiTypeServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.MarkByQuestHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.MarkByQuestHandler._MarkByQuestHandler__extractCount (Runtime class dictionary)
- gui.game_control.AwardController.MarkByQuestHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.MarkByQuestHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.MarkByQuestHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.MarkByQuestHandler._MarkByQuestHandler__showMessage (Runtime class dictionary)
- gui.game_control.AwardController.IAwardController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.AwardController.RecruitHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.RecruitHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.RecruitHandler._showWindow (Runtime class dictionary)
- gui.game_control.AwardController.RecruitHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.RecruitHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.RecruitHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.RecruitHandler._needToShowAward (Runtime class dictionary)
- gui.game_control.AwardController._NonOverlappingStarBehaviorDescr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController._NonOverlappingStarBehaviorDescr - **DECLARES_METHOD** -> gui.game_control.AwardController._NonOverlappingStarBehaviorDescr.hasAnyOverlap (Runtime class dictionary)
- gui.game_control.AwardController.PersonalMissionOperationUnlockedHandler - **INHERITS** -> gui.game_control.AwardController.BattleQuestsAutoWindowHandler (Runtime class __bases__)
- gui.game_control.AwardController.PersonalMissionOperationUnlockedHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PersonalMissionOperationUnlockedHandler._getSysMsgTypes (Runtime class dictionary)
- gui.game_control.AwardController.PersonalMissionOperationUnlockedHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PersonalMissionOperationUnlockedHandler._showWindow (Runtime class dictionary)
- gui.game_control.AwardController.PersonalMissionOperationUnlockedHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PersonalMissionOperationUnlockedHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.PersonalMissionOperationUnlockedHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PersonalMissionOperationUnlockedHandler._needToShowAward (Runtime class dictionary)
- gui.game_control.AwardController - **IMPORTS** -> gui.server_events.awards (Runtime module namespace reference)
- gui.game_control.AwardController.VehiclesBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.game_control.AwardController.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.VehiclesBonus.formattedList (Runtime class dictionary)
- gui.game_control.AwardController.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.VehiclesBonus.formatValue (Runtime class dictionary)
- gui.game_control.AwardController.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- gui.game_control.AwardController.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.VehiclesBonus.getIconLabel (Runtime class dictionary)
- gui.game_control.AwardController.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.VehiclesBonus.getRentCycle (Runtime class dictionary)
- gui.game_control.AwardController.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- gui.game_control.AwardController.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.VehiclesBonus.getRentWins (Runtime class dictionary)
- gui.game_control.AwardController.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.game_control.AwardController.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- gui.game_control.AwardController.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- gui.game_control.AwardController.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- gui.game_control.AwardController.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.VehiclesBonus.getRentSeason (Runtime class dictionary)
- gui.game_control.AwardController.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.VehiclesBonus.getIcon (Runtime class dictionary)
- gui.game_control.AwardController.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.VehiclesBonus.format (Runtime class dictionary)
- gui.game_control.AwardController.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.VehiclesBonus.getVehicles (Runtime class dictionary)
- gui.game_control.AwardController.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- gui.game_control.AwardController.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.VehiclesBonus.compensation (Runtime class dictionary)
- gui.game_control.AwardController.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.VehiclesBonus.getRentDays (Runtime class dictionary)
- gui.game_control.AwardController.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- gui.game_control.AwardController.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.VehiclesBonus.getRentBattles (Runtime class dictionary)
- gui.game_control.AwardController.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.VehiclesBonus.getRentInfo (Runtime class dictionary)
- gui.game_control.AwardController.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- gui.game_control.AwardController.VehiclesBonus - **DECLARES_METHOD** -> gui.game_control.AwardController.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- gui.game_control.AwardController.SCH_CLIENT_MSG_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController.ChallengeTokenType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController.TokenQuestsWindowHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.TokenQuestsWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.TokenQuestsWindowHandler._showWindow (Runtime class dictionary)
- gui.game_control.AwardController.TokenQuestsWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.TokenQuestsWindowHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.PersonalMissionAutoWindowHandler - **INHERITS** -> gui.game_control.AwardController.BattleQuestsAutoWindowHandler (Runtime class __bases__)
- gui.game_control.AwardController.PersonalMissionAutoWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PersonalMissionAutoWindowHandler._showWindow (Runtime class dictionary)
- gui.game_control.AwardController.PersonalMissionAutoWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PersonalMissionAutoWindowHandler._getContext (Runtime class dictionary)
- gui.game_control.AwardController.PersonalMissionAutoWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PersonalMissionAutoWindowHandler._isAppropriate (Runtime class dictionary)
- gui.game_control.AwardController.PersonalMissionAutoWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PersonalMissionAutoWindowHandler._needToShowAward (Runtime class dictionary)
- gui.game_control.AwardController - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.AwardController.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.getState (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.getTier (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.game_control.AwardController.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.game_control.AwardController.ChallengesFailHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.ChallengesFailHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.ChallengesFailHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.game_control.AwardController - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.AwardController.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- gui.game_control.AwardController.range - **DECLARES_METHOD** -> gui.game_control.AwardController.range.count (Runtime class dictionary)
- gui.game_control.AwardController.range - **DECLARES_METHOD** -> gui.game_control.AwardController.range.index (Runtime class dictionary)
- gui.game_control.AwardController.range - **DECLARES_PROPERTY** -> gui.game_control.AwardController.range.stop (Runtime property descriptor)
- gui.game_control.AwardController.range - **DECLARES_PROPERTY** -> gui.game_control.AwardController.range.start (Runtime property descriptor)
- gui.game_control.AwardController.range - **DECLARES_PROPERTY** -> gui.game_control.AwardController.range.step (Runtime property descriptor)
- gui.game_control.AwardController.range - **DECLARES_METHOD** -> gui.game_control.AwardController.range._newrange__getitem_slice (Runtime class dictionary)
- gui.game_control.AwardController.EliteWindowHandler - **INHERITS** -> gui.game_control.AwardController.AwardHandler (Runtime class __bases__)
- gui.game_control.AwardController.EliteWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.EliteWindowHandler.fini (Runtime class dictionary)
- gui.game_control.AwardController.EliteWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.EliteWindowHandler.init (Runtime class dictionary)
- gui.game_control.AwardController.EliteWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.EliteWindowHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.EliteWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.EliteWindowHandler._needToShowAward (Runtime class dictionary)
- gui.game_control.AwardController.ILimitedUIController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.AwardController.ILimitedUIController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ILimitedUIController.isInited (Runtime property descriptor)
- gui.game_control.AwardController.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.AwardController.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.game_control.AwardController.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.AwardController.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.game_control.AwardController.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.AwardController.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.game_control.AwardController.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.AwardController.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.game_control.AwardController.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.AwardController.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.game_control.AwardController.ILimitedUIController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.game_control.AwardController.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.AwardController.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.game_control.AwardController.ILimitedUIController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ILimitedUIController.version (Runtime property descriptor)
- gui.game_control.AwardController.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.AwardController.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.game_control.AwardController.ILimitedUIController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.game_control.AwardController.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.AwardController.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.game_control.AwardController.ILimitedUIController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.game_control.AwardController.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.game_control.AwardController.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IGuiLoader.scale (Runtime property descriptor)
- gui.game_control.AwardController.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.game_control.AwardController.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.game_control.AwardController.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IGuiLoader.formatters (Runtime property descriptor)
- gui.game_control.AwardController.IGuiLoader - **DECLARES_METHOD** -> gui.game_control.AwardController.IGuiLoader.fini (Runtime class dictionary)
- gui.game_control.AwardController.IGuiLoader - **DECLARES_METHOD** -> gui.game_control.AwardController.IGuiLoader.init (Runtime class dictionary)
- gui.game_control.AwardController.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.game_control.AwardController.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.game_control.AwardController.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.game_control.AwardController.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IGuiLoader.tutorial (Runtime property descriptor)
- gui.game_control.AwardController.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.isPaused (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getState (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.isActive (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.isBought (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.isVisible (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.game_control.AwardController.IBattlePassController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.game_control.AwardController.DedicationReward - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.DedicationReward - **DECLARES_METHOD** -> gui.game_control.AwardController.DedicationReward.fini (Runtime class dictionary)
- gui.game_control.AwardController.DedicationReward - **DECLARES_METHOD** -> gui.game_control.AwardController.DedicationReward._DedicationReward__processOrHold (Runtime class dictionary)
- gui.game_control.AwardController.DedicationReward - **DECLARES_METHOD** -> gui.game_control.AwardController.DedicationReward._showDedicationReward (Runtime class dictionary)
- gui.game_control.AwardController.DedicationReward - **DECLARES_METHOD** -> gui.game_control.AwardController.DedicationReward._showAward (Runtime class dictionary)
- gui.game_control.AwardController.DedicationReward - **DECLARES_METHOD** -> gui.game_control.AwardController.DedicationReward._DedicationReward__onSpaceCreated (Runtime class dictionary)
- gui.game_control.AwardController.DedicationReward - **DECLARES_METHOD** -> gui.game_control.AwardController.DedicationReward._DedicationReward__unlock (Runtime class dictionary)
- gui.game_control.AwardController.RenewableSubscriptionHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.RenewableSubscriptionHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.RenewableSubscriptionHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.RenewableSubscriptionHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.RenewableSubscriptionHandler._needToShowAward (Runtime class dictionary)
- gui.game_control.AwardController.IMapboxController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.AwardController.IMapboxController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.AwardController.IMapboxController - **DECLARES_METHOD** -> gui.game_control.AwardController.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.game_control.AwardController.IMapboxController - **DECLARES_METHOD** -> gui.game_control.AwardController.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.game_control.AwardController.IMapboxController - **DECLARES_METHOD** -> gui.game_control.AwardController.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.game_control.AwardController.IMapboxController - **DECLARES_METHOD** -> gui.game_control.AwardController.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.game_control.AwardController.IMapboxController - **DECLARES_METHOD** -> gui.game_control.AwardController.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.game_control.AwardController.IMapboxController - **DECLARES_METHOD** -> gui.game_control.AwardController.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.game_control.AwardController.IMapboxController - **DECLARES_METHOD** -> gui.game_control.AwardController.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.game_control.AwardController.IMapboxController - **DECLARES_METHOD** -> gui.game_control.AwardController.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.game_control.AwardController.IMapboxController - **DECLARES_METHOD** -> gui.game_control.AwardController.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.game_control.AwardController.IMapboxController - **DECLARES_METHOD** -> gui.game_control.AwardController.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.game_control.AwardController.IMapboxController - **DECLARES_METHOD** -> gui.game_control.AwardController.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.game_control.AwardController.IMapboxController - **DECLARES_METHOD** -> gui.game_control.AwardController.IMapboxController.isEnabled (Runtime class dictionary)
- gui.game_control.AwardController.IMapboxController - **DECLARES_METHOD** -> gui.game_control.AwardController.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.game_control.AwardController.IMapboxController - **DECLARES_METHOD** -> gui.game_control.AwardController.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.game_control.AwardController.IMapboxController - **DECLARES_METHOD** -> gui.game_control.AwardController.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.game_control.AwardController.IMapboxController - **DECLARES_METHOD** -> gui.game_control.AwardController.IMapboxController.isActive (Runtime class dictionary)
- gui.game_control.AwardController.IMapboxController - **DECLARES_METHOD** -> gui.game_control.AwardController.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.game_control.AwardController.IMapboxController - **DECLARES_METHOD** -> gui.game_control.AwardController.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.game_control.AwardController.IMapboxController - **DECLARES_METHOD** -> gui.game_control.AwardController.IMapboxController.showSurvey (Runtime class dictionary)
- gui.game_control.AwardController.IMapboxController - **DECLARES_METHOD** -> gui.game_control.AwardController.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.game_control.AwardController.IMapboxController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IMapboxController.surveyManager (Runtime property descriptor)
- gui.game_control.AwardController.ChallengeMainRewardTypes - **INHERITS** -> challenges_common._Enum (Runtime class __bases__)
- gui.game_control.AwardController.ChallengeMainRewardTypes - **DECLARES_METHOD** -> gui.game_control.AwardController.ChallengeMainRewardTypes._member_type_ (Runtime class dictionary)
- gui.game_control.AwardController.GFNotificationTemplates - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.AwardController.QUEST_AWARD_POSTFIX - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController.SYSTEM_MESSAGES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.game_control.AwardController.SYSTEM_MESSAGES.all (Runtime class dictionary)
- gui.game_control.AwardController.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.game_control.AwardController.SYSTEM_MESSAGES.unit_errors (Runtime class dictionary)
- gui.game_control.AwardController.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.game_control.AwardController.SYSTEM_MESSAGES.unitbrowser_errors (Runtime class dictionary)
- gui.game_control.AwardController.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.game_control.AwardController.SYSTEM_MESSAGES.prebattle_request_name (Runtime class dictionary)
- gui.game_control.AwardController.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.game_control.AwardController.SYSTEM_MESSAGES.getWalletStatus (Runtime class dictionary)
- gui.game_control.AwardController.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.game_control.AwardController.SYSTEM_MESSAGES.unit_warnings (Runtime class dictionary)
- gui.game_control.AwardController.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.game_control.AwardController.SYSTEM_MESSAGES.unit_notification_divisiontype (Runtime class dictionary)
- gui.game_control.AwardController.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.game_control.AwardController.SYSTEM_MESSAGES.getRankedNotificationBonusName (Runtime class dictionary)
- gui.game_control.AwardController.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.game_control.AwardController.SYSTEM_MESSAGES.unit_notification (Runtime class dictionary)
- gui.game_control.AwardController.MapboxProgressionRewardHandler - **INHERITS** -> gui.game_control.AwardController.AwardHandler (Runtime class __bases__)
- gui.game_control.AwardController.MapboxProgressionRewardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.MapboxProgressionRewardHandler._needToShowAward (Runtime class dictionary)
- gui.game_control.AwardController.MapboxProgressionRewardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.MapboxProgressionRewardHandler.fini (Runtime class dictionary)
- gui.game_control.AwardController.MapboxProgressionRewardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.MapboxProgressionRewardHandler.init (Runtime class dictionary)
- gui.game_control.AwardController.MapboxProgressionRewardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.MapboxProgressionRewardHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.PunishWindowHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.PunishWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PunishWindowHandler._showWarningWindow (Runtime class dictionary)
- gui.game_control.AwardController.PunishWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PunishWindowHandler._showBanWindow (Runtime class dictionary)
- gui.game_control.AwardController.PunishWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PunishWindowHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.PunishWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PunishWindowHandler._showPenaltyWindow (Runtime class dictionary)
- gui.game_control.AwardController.PunishWindowHandler - **DECLARES_PROPERTY** -> gui.game_control.AwardController.PunishWindowHandler.channelType (Runtime property descriptor)
- gui.game_control.AwardController.ChallengesWinHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.ChallengesWinHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.ChallengesWinHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.ChallengesWinHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.ChallengesWinHandler._needToShowAward (Runtime class dictionary)
- gui.game_control.AwardController.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.game_control.AwardController.IGoodiesCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IGoodiesCache.fini (Runtime class dictionary)
- gui.game_control.AwardController.IGoodiesCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.game_control.AwardController.IGoodiesCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IGoodiesCache.clear (Runtime class dictionary)
- gui.game_control.AwardController.IGoodiesCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.game_control.AwardController.IGoodiesCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.game_control.AwardController.IGoodiesCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.game_control.AwardController.IGoodiesCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.game_control.AwardController.IGoodiesCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.game_control.AwardController.IGoodiesCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IGoodiesCache.init (Runtime class dictionary)
- gui.game_control.AwardController.IGoodiesCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.game_control.AwardController.IGoodiesCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.game_control.AwardController.IGoodiesCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.game_control.AwardController.IGoodiesCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.game_control.AwardController.IGoodiesCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.game_control.AwardController.ISoundsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController.ISoundsController - **DECLARES_METHOD** -> gui.game_control.AwardController.ISoundsController.setEnvForSpace (Runtime class dictionary)
- gui.game_control.AwardController.ISoundsController - **DECLARES_METHOD** -> gui.game_control.AwardController.ISoundsController.enable (Runtime class dictionary)
- gui.game_control.AwardController.ISoundsController - **DECLARES_METHOD** -> gui.game_control.AwardController.ISoundsController.isEnabled (Runtime class dictionary)
- gui.game_control.AwardController.ISoundsController - **DECLARES_METHOD** -> gui.game_control.AwardController.ISoundsController.stop (Runtime class dictionary)
- gui.game_control.AwardController.ISoundsController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISoundsController.system (Runtime property descriptor)
- gui.game_control.AwardController.ISoundsController - **DECLARES_METHOD** -> gui.game_control.AwardController.ISoundsController.fini (Runtime class dictionary)
- gui.game_control.AwardController.ISoundsController - **DECLARES_METHOD** -> gui.game_control.AwardController.ISoundsController.start (Runtime class dictionary)
- gui.game_control.AwardController.ISoundsController - **DECLARES_METHOD** -> gui.game_control.AwardController.ISoundsController.init (Runtime class dictionary)
- gui.game_control.AwardController.ISoundsController - **DECLARES_METHOD** -> gui.game_control.AwardController.ISoundsController.disable (Runtime class dictionary)
- gui.game_control.AwardController.ClanSupplyPurchaseHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.ClanSupplyPurchaseHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.ClanSupplyPurchaseHandler._needToShowAward (Runtime class dictionary)
- gui.game_control.AwardController.ClanSupplyPurchaseHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.ClanSupplyPurchaseHandler._ClanSupplyPurchaseHandler__tryToShowAwards (Runtime class dictionary)
- gui.game_control.AwardController.ClanSupplyPurchaseHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.ClanSupplyPurchaseHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.PENALTY_TYPES - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.AwardController.PENALTY_TYPES - **DECLARES_METHOD** -> gui.game_control.AwardController.PENALTY_TYPES._member_type_ (Runtime class dictionary)
- gui.game_control.AwardController.DailyQuestHandlerBase - **INHERITS** -> gui.game_control.AwardController.MultiTypeServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.DailyQuestHandlerBase - **DECLARES_METHOD** -> gui.game_control.AwardController.DailyQuestHandlerBase._DailyQuestHandlerBase__checkQuestsData (Runtime class dictionary)
- gui.game_control.AwardController.DailyQuestHandlerBase - **DECLARES_METHOD** -> gui.game_control.AwardController.DailyQuestHandlerBase._needToShowAward (Runtime class dictionary)
- gui.game_control.AwardController.DailyQuestHandlerBase - **DECLARES_METHOD** -> gui.game_control.AwardController.DailyQuestHandlerBase._DailyQuestHandlerBase__fillCompletedQuests (Runtime class dictionary)
- gui.game_control.AwardController.DailyQuestHandlerBase - **DECLARES_METHOD** -> gui.game_control.AwardController.DailyQuestHandlerBase.fini (Runtime class dictionary)
- gui.game_control.AwardController.DailyQuestHandlerBase - **DECLARES_METHOD** -> gui.game_control.AwardController.DailyQuestHandlerBase._filterQuests (Runtime class dictionary)
- gui.game_control.AwardController.DailyQuestHandlerBase - **DECLARES_METHOD** -> gui.game_control.AwardController.DailyQuestHandlerBase._filterDailyQuests (Runtime class dictionary)
- gui.game_control.AwardController.DailyQuestHandlerBase - **DECLARES_METHOD** -> gui.game_control.AwardController.DailyQuestHandlerBase._DailyQuestHandlerBase__onEventCacheSyncCompleted (Runtime class dictionary)
- gui.game_control.AwardController.DailyQuestHandlerBase - **DECLARES_METHOD** -> gui.game_control.AwardController.DailyQuestHandlerBase.clear (Runtime class dictionary)
- gui.game_control.AwardController - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.AwardController.WindowNotificationCommand - **INHERITS** -> gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- gui.game_control.AwardController.WindowNotificationCommand - **DECLARES_METHOD** -> gui.game_control.AwardController.WindowNotificationCommand.execute (Runtime class dictionary)
- gui.game_control.AwardController.WindowNotificationCommand - **DECLARES_METHOD** -> gui.game_control.AwardController.WindowNotificationCommand.init (Runtime class dictionary)
- gui.game_control.AwardController.WindowNotificationCommand - **DECLARES_METHOD** -> gui.game_control.AwardController.WindowNotificationCommand.fini (Runtime class dictionary)
- gui.game_control.AwardController.WindowNotificationCommand - **DECLARES_METHOD** -> gui.game_control.AwardController.WindowNotificationCommand.getWindow (Runtime class dictionary)
- gui.game_control.AwardController.DynamicBonusHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.DynamicBonusHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.DynamicBonusHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.AwardController - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.game_control.AwardController - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- gui.game_control.AwardController.CustomizationEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.game_control.AwardController.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.AwardController.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.game_control.AwardController.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISettingsCore.isReady (Runtime property descriptor)
- gui.game_control.AwardController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.AwardController.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.game_control.AwardController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.AwardController.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.game_control.AwardController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.AwardController.ISettingsCore.applySetting (Runtime class dictionary)
- gui.game_control.AwardController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.AwardController.ISettingsCore.fini (Runtime class dictionary)
- gui.game_control.AwardController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.AwardController.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.game_control.AwardController.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.game_control.AwardController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.AwardController.ISettingsCore.packSettings (Runtime class dictionary)
- gui.game_control.AwardController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.AwardController.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.game_control.AwardController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.AwardController.ISettingsCore.clear (Runtime class dictionary)
- gui.game_control.AwardController.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.game_control.AwardController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.AwardController.ISettingsCore.init (Runtime class dictionary)
- gui.game_control.AwardController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.AwardController.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.game_control.AwardController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.AwardController.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.game_control.AwardController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.AwardController.ISettingsCore.getSetting (Runtime class dictionary)
- gui.game_control.AwardController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.AwardController.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.game_control.AwardController.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISettingsCore.storages (Runtime property descriptor)
- gui.game_control.AwardController.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ISettingsCore.options (Runtime property descriptor)
- gui.game_control.AwardController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.AwardController.ISettingsCore.applySettings (Runtime class dictionary)
- gui.game_control.AwardController.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.AwardController.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.game_control.AwardController.MotiveQuestsWindowHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.MotiveQuestsWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.MotiveQuestsWindowHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.IChallengesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.AwardController.IChallengesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IChallengesController.isEnoughMoneyForRestart (Runtime class dictionary)
- gui.game_control.AwardController.IChallengesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IChallengesController.getSoonEndingChallenges (Runtime class dictionary)
- gui.game_control.AwardController.IChallengesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IChallengesController.getSortedChallenges (Runtime class dictionary)
- gui.game_control.AwardController.IChallengesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IChallengesController.isChallengeCompleted (Runtime class dictionary)
- gui.game_control.AwardController.IChallengesController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IChallengesController.systemConfig (Runtime property descriptor)
- gui.game_control.AwardController.IChallengesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IChallengesController.getSoonEndingChallengesForCompletions (Runtime class dictionary)
- gui.game_control.AwardController.IChallengesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IChallengesController.getNearestChallengeFinishTime (Runtime class dictionary)
- gui.game_control.AwardController.IChallengesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IChallengesController.surrenderChallenge (Runtime class dictionary)
- gui.game_control.AwardController.IChallengesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IChallengesController.iterChallenges (Runtime class dictionary)
- gui.game_control.AwardController.IChallengesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IChallengesController.restartChallenge (Runtime class dictionary)
- gui.game_control.AwardController.IChallengesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IChallengesController.getChallengeProgress (Runtime class dictionary)
- gui.game_control.AwardController.IChallengesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IChallengesController.getTimeToNearestChallengeEnd (Runtime class dictionary)
- gui.game_control.AwardController.IChallengesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IChallengesController.challengesAvailableForCompletions (Runtime class dictionary)
- gui.game_control.AwardController.IChallengesController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IChallengesController.isEnabled (Runtime property descriptor)
- gui.game_control.AwardController.IChallengesController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IChallengesController.activeChallengeID (Runtime property descriptor)
- gui.game_control.AwardController.IChallengesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IChallengesController.availableChallenges (Runtime class dictionary)
- gui.game_control.AwardController.IChallengesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IChallengesController.activateChallenge (Runtime class dictionary)
- gui.game_control.AwardController.IChallengesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IChallengesController.getTimeToUpdateAvailableChallenges (Runtime class dictionary)
- gui.game_control.AwardController.IChallengesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IChallengesController.getChallenge (Runtime class dictionary)
- gui.game_control.AwardController.AwardHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController.AwardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.AwardHandler.fini (Runtime class dictionary)
- gui.game_control.AwardController.AwardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.AwardHandler.handle (Runtime class dictionary)
- gui.game_control.AwardController.AwardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.AwardHandler._needToShowAward (Runtime class dictionary)
- gui.game_control.AwardController.AwardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.AwardHandler.stop (Runtime class dictionary)
- gui.game_control.AwardController.AwardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.AwardHandler.start (Runtime class dictionary)
- gui.game_control.AwardController.AwardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.AwardHandler.init (Runtime class dictionary)
- gui.game_control.AwardController.AwardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.AwardHandler.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.AwardController.AwardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.AwardHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.AwardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.AwardHandler.isShowCongrats (Runtime class dictionary)
- gui.game_control.AwardController.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.AwardController.PersonalMissionOperationAwardHandler - **INHERITS** -> gui.game_control.AwardController.BattleQuestsAutoWindowHandler (Runtime class __bases__)
- gui.game_control.AwardController.PersonalMissionOperationAwardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PersonalMissionOperationAwardHandler._PersonalMissionOperationAwardHandler__isChampionBadgeQuest (Runtime class dictionary)
- gui.game_control.AwardController.PersonalMissionOperationAwardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PersonalMissionOperationAwardHandler._showWindow (Runtime class dictionary)
- gui.game_control.AwardController.PersonalMissionOperationAwardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PersonalMissionOperationAwardHandler.init (Runtime class dictionary)
- gui.game_control.AwardController.PersonalMissionOperationAwardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PersonalMissionOperationAwardHandler._needToShowAward (Runtime class dictionary)
- gui.game_control.AwardController.PersonalMissionOperationAwardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PersonalMissionOperationAwardHandler._PersonalMissionOperationAwardHandler__getFinalTokenQuestIdsByOperationId (Runtime class dictionary)
- gui.game_control.AwardController.PersonalMissionOperationAwardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PersonalMissionOperationAwardHandler.fini (Runtime class dictionary)
- gui.game_control.AwardController.PersonalMissionOperationAwardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PersonalMissionOperationAwardHandler._getSysMsgTypes (Runtime class dictionary)
- gui.game_control.AwardController.PersonalMissionOperationAwardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PersonalMissionOperationAwardHandler._PersonalMissionOperationAwardHandler__onAwardScreenClose (Runtime class dictionary)
- gui.game_control.AwardController.PersonalMissionOperationAwardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PersonalMissionOperationAwardHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.IWinbackController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.AwardController.IWinbackController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWinbackController.parseOfferToken (Runtime class dictionary)
- gui.game_control.AwardController.IWinbackController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWinbackController.isFinished (Runtime class dictionary)
- gui.game_control.AwardController.IWinbackController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IWinbackController.winbackPromoURL (Runtime property descriptor)
- gui.game_control.AwardController.IWinbackController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- gui.game_control.AwardController.IWinbackController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWinbackController.getQuestType (Runtime class dictionary)
- gui.game_control.AwardController.IWinbackController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- gui.game_control.AwardController.IWinbackController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- gui.game_control.AwardController.IWinbackController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWinbackController.getQuestIdx (Runtime class dictionary)
- gui.game_control.AwardController.IWinbackController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IWinbackController.winbackConfig (Runtime property descriptor)
- gui.game_control.AwardController.IWinbackController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWinbackController.isEnabled (Runtime class dictionary)
- gui.game_control.AwardController.IWinbackController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IWinbackController.winbackQuests (Runtime property descriptor)
- gui.game_control.AwardController.IWinbackController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWinbackController.isWinbackQuest (Runtime class dictionary)
- gui.game_control.AwardController.IWinbackController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWinbackController.isPromoEnabled (Runtime class dictionary)
- gui.game_control.AwardController.IWinbackController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWinbackController.isModeAvailable (Runtime class dictionary)
- gui.game_control.AwardController.IWinbackController - **DECLARES_METHOD** -> gui.game_control.AwardController.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- gui.game_control.AwardController.IViewLifecycleHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController.IViewLifecycleHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.IViewLifecycleHandler.onViewDestroyed (Runtime class dictionary)
- gui.game_control.AwardController.IViewLifecycleHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.IViewLifecycleHandler.onViewAlreadyCreated (Runtime class dictionary)
- gui.game_control.AwardController.IViewLifecycleHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.IViewLifecycleHandler.onViewLoading (Runtime class dictionary)
- gui.game_control.AwardController.IViewLifecycleHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.IViewLifecycleHandler.onViewCreated (Runtime class dictionary)
- gui.game_control.AwardController.IViewLifecycleHandler - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IViewLifecycleHandler.monitoredViewKeys (Runtime property descriptor)
- gui.game_control.AwardController.IViewLifecycleHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.IViewLifecycleHandler.onViewLoaded (Runtime class dictionary)
- gui.game_control.AwardController.IViewLifecycleHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.IViewLifecycleHandler.onViewAlreadyLoaded (Runtime class dictionary)
- gui.game_control.AwardController.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController.CollectorVehicleConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController.PersonalMissionBonusHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.PersonalMissionBonusHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PersonalMissionBonusHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.PersonalMissionBonusHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PersonalMissionBonusHandler._needToShowAward (Runtime class dictionary)
- gui.game_control.AwardController.PrestigeMilestonesAwardWindowHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.PrestigeMilestonesAwardWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PrestigeMilestonesAwardWindowHandler._needToShowAward (Runtime class dictionary)
- gui.game_control.AwardController.PrestigeMilestonesAwardWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PrestigeMilestonesAwardWindowHandler._PrestigeMilestonesAwardWindowHandler__parseReward (Runtime class dictionary)
- gui.game_control.AwardController.PrestigeMilestonesAwardWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PrestigeMilestonesAwardWindowHandler._PrestigeMilestonesAwardWindowHandler__parseMessage (Runtime class dictionary)
- gui.game_control.AwardController.PrestigeMilestonesAwardWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PrestigeMilestonesAwardWindowHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.BattleMattersQuestsHandler - **INHERITS** -> gui.game_control.AwardController.MultiTypeServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.BattleMattersQuestsHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.BattleMattersQuestsHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.BattleMattersQuestsHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.BattleMattersQuestsHandler._needToShowAward (Runtime class dictionary)
- gui.game_control.AwardController.BattlePassBuyEmptyHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.BattlePassBuyEmptyHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.BattlePassBuyEmptyHandler._BattlePassBuyEmptyHandler__isBattlePassOpen (Runtime class dictionary)
- gui.game_control.AwardController.BattlePassBuyEmptyHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.BattlePassBuyEmptyHandler._BattlePassBuyEmptyHandler__onAwardShown (Runtime class dictionary)
- gui.game_control.AwardController.BattlePassBuyEmptyHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.BattlePassBuyEmptyHandler._needToShowAward (Runtime class dictionary)
- gui.game_control.AwardController.BattlePassBuyEmptyHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.BattlePassBuyEmptyHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.WinbackRewardWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyNotificationWindow (Runtime class __bases__)
- gui.game_control.AwardController.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.buyItems (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.fini (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.createCtx (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.getStyles (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.init (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.getPaints (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.getItems (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_PROPERTY** -> gui.game_control.AwardController.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.getCtx (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.game_control.AwardController.ICustomizationService - **DECLARES_METHOD** -> gui.game_control.AwardController.ICustomizationService.sellItem (Runtime class dictionary)
- gui.game_control.AwardController.RankedQuestsHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.RankedQuestsHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.RankedQuestsHandler._RankedQuestsHandler__showSeasonAward (Runtime class dictionary)
- gui.game_control.AwardController.RankedQuestsHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.RankedQuestsHandler._RankedQuestsHandler__showFinalAward (Runtime class dictionary)
- gui.game_control.AwardController.RankedQuestsHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.RankedQuestsHandler._RankedQuestsHandler__processQuests (Runtime class dictionary)
- gui.game_control.AwardController.RankedQuestsHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.RankedQuestsHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.RankedQuestsHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.RankedQuestsHandler._RankedQuestsHandler__showFinalLeaderAward (Runtime class dictionary)
- gui.game_control.AwardController.filter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController.filter - **DECLARES_METHOD** -> gui.game_control.AwardController.filter.next (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.fini (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.init (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.isActive (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.game_control.AwardController.IBattleMattersController - **DECLARES_METHOD** -> gui.game_control.AwardController.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.game_control.AwardController.MultipleProductAwardRewardsMainPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController.MultipleProductAwardRewardsMainPacker - **DECLARES_METHOD** -> gui.game_control.AwardController.MultipleProductAwardRewardsMainPacker.getWholeBonusesData (Runtime class dictionary)
- gui.game_control.AwardController.MultipleProductAwardRewardsMainPacker - **DECLARES_METHOD** -> gui.game_control.AwardController.MultipleProductAwardRewardsMainPacker._MultipleProductAwardRewardsMainPacker__extendSortedBonusList (Runtime class dictionary)
- gui.game_control.AwardController.MultipleProductAwardRewardsMainPacker - **DECLARES_METHOD** -> gui.game_control.AwardController.MultipleProductAwardRewardsMainPacker._MultipleProductAwardRewardsMainPacker__prefetchEssentialData (Runtime class dictionary)
- gui.game_control.AwardController.BattlePassRewardReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController.TimeFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController.TimeFormatter - **DECLARES_METHOD** -> gui.game_control.AwardController.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- gui.game_control.AwardController.TimeFormatter - **DECLARES_METHOD** -> gui.game_control.AwardController.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- gui.game_control.AwardController.TimeFormatter - **DECLARES_METHOD** -> gui.game_control.AwardController.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- gui.game_control.AwardController.TimeFormatter - **DECLARES_METHOD** -> gui.game_control.AwardController.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- gui.game_control.AwardController.TimeFormatter - **DECLARES_METHOD** -> gui.game_control.AwardController.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- gui.game_control.AwardController.TimeFormatter - **DECLARES_METHOD** -> gui.game_control.AwardController.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- gui.game_control.AwardController.TimeFormatter - **DECLARES_METHOD** -> gui.game_control.AwardController.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- gui.game_control.AwardController.TimeFormatter - **DECLARES_METHOD** -> gui.game_control.AwardController.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- gui.game_control.AwardController.TimeFormatter - **DECLARES_METHOD** -> gui.game_control.AwardController.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- gui.game_control.AwardController.TimeFormatter - **DECLARES_METHOD** -> gui.game_control.AwardController.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- gui.game_control.AwardController.TimeFormatter - **DECLARES_METHOD** -> gui.game_control.AwardController.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- gui.game_control.AwardController.TimeFormatter - **DECLARES_METHOD** -> gui.game_control.AwardController.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- gui.game_control.AwardController.PersonalMissionWindowAfterBattleHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.PersonalMissionWindowAfterBattleHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PersonalMissionWindowAfterBattleHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.PersonalMissionWindowAfterBattleHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PersonalMissionWindowAfterBattleHandler._needToShowAward (Runtime class dictionary)
- gui.game_control.AwardController - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)
- gui.game_control.AwardController.INotificationWindowController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.AwardController.INotificationWindowController - **DECLARES_METHOD** -> gui.game_control.AwardController.INotificationWindowController.releasePostponed (Runtime class dictionary)
- gui.game_control.AwardController.INotificationWindowController - **DECLARES_METHOD** -> gui.game_control.AwardController.INotificationWindowController.lock (Runtime class dictionary)
- gui.game_control.AwardController.INotificationWindowController - **DECLARES_METHOD** -> gui.game_control.AwardController.INotificationWindowController.clear (Runtime class dictionary)
- gui.game_control.AwardController.INotificationWindowController - **DECLARES_METHOD** -> gui.game_control.AwardController.INotificationWindowController.isExecuting (Runtime class dictionary)
- gui.game_control.AwardController.INotificationWindowController - **DECLARES_METHOD** -> gui.game_control.AwardController.INotificationWindowController.hasLock (Runtime class dictionary)
- gui.game_control.AwardController.INotificationWindowController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- gui.game_control.AwardController.INotificationWindowController - **DECLARES_METHOD** -> gui.game_control.AwardController.INotificationWindowController.unlock (Runtime class dictionary)
- gui.game_control.AwardController.INotificationWindowController - **DECLARES_METHOD** -> gui.game_control.AwardController.INotificationWindowController.append (Runtime class dictionary)
- gui.game_control.AwardController.INotificationWindowController - **DECLARES_PROPERTY** -> gui.game_control.AwardController.INotificationWindowController.postponedCount (Runtime property descriptor)
- gui.game_control.AwardController.INotificationWindowController - **DECLARES_METHOD** -> gui.game_control.AwardController.INotificationWindowController.isEnabled (Runtime class dictionary)
- gui.game_control.AwardController.INotificationWindowController - **DECLARES_METHOD** -> gui.game_control.AwardController.INotificationWindowController.postponeActive (Runtime class dictionary)
- gui.game_control.AwardController.INotificationWindowController - **DECLARES_METHOD** -> gui.game_control.AwardController.INotificationWindowController.hasWindow (Runtime class dictionary)
- gui.game_control.AwardController.CustomizationRewardHandler - **INHERITS** -> gui.game_control.AwardController.MultiTypeServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.CustomizationRewardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.CustomizationRewardHandler._getAttachments (Runtime class dictionary)
- gui.game_control.AwardController.CustomizationRewardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.CustomizationRewardHandler._onInterruptClosed (Runtime class dictionary)
- gui.game_control.AwardController.CustomizationRewardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.CustomizationRewardHandler._onSpaceCreate (Runtime class dictionary)
- gui.game_control.AwardController.CustomizationRewardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.CustomizationRewardHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.CustomizationRewardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.CustomizationRewardHandler.fini (Runtime class dictionary)
- gui.game_control.AwardController.CustomizationRewardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.CustomizationRewardHandler._show (Runtime class dictionary)
- gui.game_control.AwardController.CustomizationRewardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.CustomizationRewardHandler._needToShowAward (Runtime class dictionary)
- gui.game_control.AwardController.CustomizationRewardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.CustomizationRewardHandler._isAllowedByQuest (Runtime class dictionary)
- gui.game_control.AwardController.CustomizationRewardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.CustomizationRewardHandler.init (Runtime class dictionary)
- gui.game_control.AwardController.CustomizationRewardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.CustomizationRewardHandler.ElementInfo (Runtime class dictionary)
- gui.game_control.AwardController.CustomizationRewardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.CustomizationRewardHandler.sortedMethod (Runtime class dictionary)
- gui.game_control.AwardController.CustomizationRewardHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.CustomizationRewardHandler._showReward (Runtime class dictionary)
- gui.game_control.AwardController.PrestigeAwardWindowHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.PrestigeAwardWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PrestigeAwardWindowHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.PrestigeAwardWindowHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PrestigeAwardWindowHandler._needToShowAward (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettingsHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController.AccountSettingsHelper - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettingsHelper.welcomeScreenShown (Runtime class dictionary)
- gui.game_control.AwardController.AccountSettingsHelper - **DECLARES_METHOD** -> gui.game_control.AwardController.AccountSettingsHelper.isWelcomeScreenShown (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.AwardController.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.game_control.AwardController.IRankedBattlesController - **DECLARES_METHOD** -> gui.game_control.AwardController.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.game_control.AwardController.Rarity - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController.PiggyBankOpenHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.PiggyBankOpenHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PiggyBankOpenHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.PiggyBankOpenHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.PiggyBankOpenHandler._PiggyBankOpenHandler__isPremiumEnable (Runtime class dictionary)
- gui.game_control.AwardController - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.game_control.AwardController.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.AwardController.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.AwardController.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IItemsCache.items (Runtime property descriptor)
- gui.game_control.AwardController.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.AwardController.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.AwardController.IItemsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IItemsCache.update (Runtime class dictionary)
- gui.game_control.AwardController.IItemsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.AwardController.IItemsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IItemsCache.init (Runtime class dictionary)
- gui.game_control.AwardController.IItemsCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.AwardController.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.AwardController.IAppLoader.changeSpace (Runtime class dictionary)
- gui.game_control.AwardController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.AwardController.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.game_control.AwardController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.AwardController.IAppLoader.createBattle (Runtime class dictionary)
- gui.game_control.AwardController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.AwardController.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.game_control.AwardController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.AwardController.IAppLoader.attachCursor (Runtime class dictionary)
- gui.game_control.AwardController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.AwardController.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.game_control.AwardController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.AwardController.IAppLoader.fini (Runtime class dictionary)
- gui.game_control.AwardController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.AwardController.IAppLoader.createLobby (Runtime class dictionary)
- gui.game_control.AwardController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.AwardController.IAppLoader.detachCursor (Runtime class dictionary)
- gui.game_control.AwardController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.AwardController.IAppLoader.showLobby (Runtime class dictionary)
- gui.game_control.AwardController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.AwardController.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.game_control.AwardController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.AwardController.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.game_control.AwardController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.AwardController.IAppLoader.syncCursor (Runtime class dictionary)
- gui.game_control.AwardController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.AwardController.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.game_control.AwardController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.AwardController.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.game_control.AwardController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.AwardController.IAppLoader.init (Runtime class dictionary)
- gui.game_control.AwardController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.AwardController.IAppLoader.getApp (Runtime class dictionary)
- gui.game_control.AwardController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.AwardController.IAppLoader.handleKey (Runtime class dictionary)
- gui.game_control.AwardController.IAppLoader - **DECLARES_METHOD** -> gui.game_control.AwardController.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.game_control.AwardController.BlueprintBonusTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController.MarkByInvoiceHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.MarkByInvoiceHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.MarkByInvoiceHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.MarkByInvoiceHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.MarkByInvoiceHandler._showMessage (Runtime class dictionary)
- gui.game_control.AwardController.ServiceChannelHandler - **INHERITS** -> gui.game_control.AwardController.AwardHandler (Runtime class __bases__)
- gui.game_control.AwardController.ServiceChannelHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.ServiceChannelHandler.fini (Runtime class dictionary)
- gui.game_control.AwardController.ServiceChannelHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.ServiceChannelHandler._needToShowAward (Runtime class dictionary)
- gui.game_control.AwardController.ServiceChannelHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.ServiceChannelHandler.init (Runtime class dictionary)
- gui.game_control.AwardController.MapBoxAwardsViewWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyNotificationWindow (Runtime class __bases__)
- gui.game_control.AwardController.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.game_control.AwardController.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- gui.game_control.AwardController.PREMIUM_TYPE - **DECLARES_METHOD** -> gui.game_control.AwardController.PREMIUM_TYPE.initialData (Runtime class dictionary)
- gui.game_control.AwardController.IPurchaseCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.AwardController.IPurchaseCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IPurchaseCache.fini (Runtime class dictionary)
- gui.game_control.AwardController.IPurchaseCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IPurchaseCache.getProductCode (Runtime class dictionary)
- gui.game_control.AwardController.IPurchaseCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IPurchaseCache.init (Runtime class dictionary)
- gui.game_control.AwardController.IPurchaseCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IPurchaseCache.canBeRequestedFromProduct (Runtime class dictionary)
- gui.game_control.AwardController.IPurchaseCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IPurchaseCache.getCachedPurchase (Runtime class dictionary)
- gui.game_control.AwardController.IPurchaseCache - **DECLARES_METHOD** -> gui.game_control.AwardController.IPurchaseCache.requestPurchaseByID (Runtime class dictionary)
- gui.game_control.AwardController.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.game_control.AwardController.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.game_control.AwardController.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.game_control.AwardController.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.game_control.AwardController.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.game_control.AwardController.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.AwardController.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.game_control.AwardController.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.AwardController.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.game_control.AwardController.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.AwardController.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.AwardController.IGlobalListener - **DECLARES_METHOD** -> gui.game_control.AwardController.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.game_control.AwardController - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.game_control.AwardController.VehicleCollectorAchievementHandler - **INHERITS** -> gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- gui.game_control.AwardController.VehicleCollectorAchievementHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.VehicleCollectorAchievementHandler._VehicleCollectorAchievementHandler__clear (Runtime class dictionary)
- gui.game_control.AwardController.VehicleCollectorAchievementHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.VehicleCollectorAchievementHandler._needToShowAward (Runtime class dictionary)
- gui.game_control.AwardController.VehicleCollectorAchievementHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.VehicleCollectorAchievementHandler._VehicleCollectorAchievementHandler__isAwardsReceived (Runtime class dictionary)
- gui.game_control.AwardController.VehicleCollectorAchievementHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.VehicleCollectorAchievementHandler._VehicleCollectorAchievementHandler__setAwards (Runtime class dictionary)
- gui.game_control.AwardController.VehicleCollectorAchievementHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.VehicleCollectorAchievementHandler.fini (Runtime class dictionary)
- gui.game_control.AwardController.VehicleCollectorAchievementHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.VehicleCollectorAchievementHandler._VehicleCollectorAchievementHandler__isNationCorrect (Runtime class dictionary)
- gui.game_control.AwardController.VehicleCollectorAchievementHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.VehicleCollectorAchievementHandler._showAward (Runtime class dictionary)
- gui.game_control.AwardController.VehicleCollectorAchievementHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.VehicleCollectorAchievementHandler._VehicleCollectorAchievementHandler__showNationalCollectorAward (Runtime class dictionary)
- gui.game_control.AwardController.VehicleCollectorAchievementHandler - **DECLARES_METHOD** -> gui.game_control.AwardController.VehicleCollectorAchievementHandler._VehicleCollectorAchievementHandler__showVehicleCollectorOfEverythingAward (Runtime class dictionary)