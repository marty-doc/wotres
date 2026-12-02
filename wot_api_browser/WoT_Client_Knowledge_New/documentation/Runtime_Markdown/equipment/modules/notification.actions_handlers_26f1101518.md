# notification.actions_handlers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/notification.actions_handlers
- **Objects:** 350
- **Updated:** 2026-12-02 11:22:07

## Objects

### notification.actions_handlers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/notification/actions_handlers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 208, 
  "attribute_names": [
    "AcceptPrbInviteHandler", 
    "ActionHandler", 
    "AdvancedAchievementButtons", 
    "AdvancedAchievementLogger", 
    "AdvancedAchievementViewKey", 
    "ApproveFriendshipHandler", 
    "BARRACKS_CONSTANTS", 
    "BigWorld", 
    "CancelFriendshipHandler", 
    "ClaimRewardForPostProgression", 
    "ClanRulesHandler", 
    "CustomizationModeSource", 
    "CustomizationModes", 
    "CustomizationTabs", 
    "DeclinePrbInviteHandler", 
    "DialogsInterface", 
    "EVENT_BUS_SCOPE", 
    "FAIRPLAY_VIOLATION_SYS_MSG_SAVED_DATA", 
    "FORTIFICATION_ALIASES", 
    "GUI_ITEM_TYPE", 
    "HangarSoundWebApi", 
    "IBattlePassController", 
    "IBattleResultsService", 
    "IBattleRoyaleController", 
    "IBrowserController", 
    "IChallengesController", 
    "ICollectionsSystemController", 
    "ICustomizationService", 
    "IHangarSpace", 
    "ILobbyContext", 
    "ILootBoxSystemController", 
    "IMapboxController", 
    "INotificationWindowController", 
    "IRankedBattlesController", 
    "IS_CHINA", 
    "ISeniorityAwardsController", 
    "IWGNPSteamAccRequestController", 
    "IWebController", 
    "IWinbackController", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "NOTIFICATION_BUTTON_STATE", 
    "NOTIFICATION_TYPE", 
    "NavigationDisabledActionHandler", 
    "NotificationPriorityLevel", 
    "NotificationsActionsHandlers", 
    "OpenCustomizationHandler", 
    "OpenPersonalMissionHandler", 
    "OpenPollHandler", 
    "PENALTY_TYPES", 
    "PREBATTLE_TYPE", 
    "PROTO_TYPE", 
    "ProlongStyleRent", 
    "QUESTS_ALIASES", 
    "R", 
    "RequestResultsContext", 
    "SFViewLoadParams", 
    "SecurityLinkHandler", 
    "SelectBattleRoyaleMode", 
    "ShowBattleResultsHandler", 
    "ShowFortBattleResultsHandler", 
    "ShowRankedBattlePageHandler", 
    "ShowRankedFinalYearHandler", 
    "ShowRankedSeasonCompleteHandler", 
    "ShowRankedYearPositionHandler", 
    "SoftException", 
    "StatusTypes", 
    "SystemMessages", 
    "VIEW_ALIAS", 
    "VehicleSelectionNotificationLogger", 
    "ViewID", 
    "Views", 
    "WGNCActionsHandler", 
    "_AVAILABLE_HANDLERS", 
    "_AcceptClanAppHandler", 
    "_AcceptClanInviteHandler", 
    "_AffirmativePM3Notification", 
    "_BattleMattersTaskReminder", 
    "_ChallengesReminderNotification", 
    "_ClaimRewardPostProgression", 
    "_ClanAppHandler", 
    "_ClanInviteHandler", 
    "_DeclineClanAppHandler", 
    "_DeclineClanInviteHandler", 
    "_LootBoxSystemAutoOpenHandler", 
    "_LootBoxesAutoOpenHandler", 
    "_OpenAchievementsScreen", 
    "_OpenAdvancedAchievementsScreen", 
    "_OpenBPExtraWillEndSoon", 
    "_OpenBarracksHandler", 
    "_OpenBattlePassChapterChoiceView", 
    "_OpenBattlePassProgressionView", 
    "_OpenChapterChoiceView", 
    "_OpenCollectionEntryHandler", 
    "_OpenCollectionHandler", 
    "_OpenCollectionRenewHandler", 
    "_OpenCollectionRewardHandler", 
    "_OpenConfirmEmailHandler", 
    "_OpenCrewPostProgression", 
    "_OpenCustomizationStylesSection", 
    "_OpenDelayedReward", 
    "_OpenEpicBattlesAfterBattleWindow", 
    "_OpenEventBoardsHandler", 
    "_OpenGoldExchangeWindow", 
    "_OpenIntegratedAuction", 
    "_OpenIntegratedAuctionFinish", 
    "_OpenIntegratedAuctionStart", 
    "_OpenLootBoxSystemHandler", 
    "_OpenLootBoxesHandler", 
    "_OpenMapboxProgression", 
    "_OpenMapboxSurvey", 
    "_OpenMissingEventsHandler", 
    "_OpenNotrecruitedHandler", 
    "_OpenNotrecruitedSysMessageHandler", 
    "_OpenPM3Operation", 
    "_OpenPersonalReservesHandler", 
    "_OpenPrestigeOnboardingWindow", 
    "_OpenPrestigeVehicleStats", 
    "_OpenProgressiveRewardView", 
    "_OpenPunishmentWindowHandler", 
    "_OpenSeniorityAwardsVehicleSelection", 
    "_OpenWinbackSelectableRewardView", 
    "_OpenWinbackSelectableRewardViewFromQuest", 
    "_OpenXpExchangeWindow", 
    "_OpentBlueprintsConvertSale", 
    "_PetSystemPetAddedNotification", 
    "_ShowArenaResultHandler", 
    "_ShowClanAppUserInfoHandler", 
    "_ShowClanAppsHandler", 
    "_ShowClanInvitesHandler", 
    "_ShowClanProfileHandler", 
    "_ShowClanSettingsFromAppsHandler", 
    "_ShowClanSettingsFromInvitesHandler", 
    "_ShowClanSettingsHandler", 
    "_WotPlusExpiredNotification", 
    "absolute_import", 
    "actions", 
    "adisp_process", 
    "backport", 
    "clan_ctxs", 
    "collectAllNotificationsActionsHandlers", 
    "createAdvancedAchievementsCatalogInitAchievementIDs", 
    "crewBooksViewedCache", 
    "decorators", 
    "defaultdict", 
    "dependency", 
    "events", 
    "first", 
    "g_currentVehicle", 
    "g_eventBus", 
    "g_preDefinedHosts", 
    "g_wgncProvider", 
    "getIntegratedAuctionUrl", 
    "getWotPlusShopUrl", 
    "hideWebBrowserOverlay", 
    "isExtraChapterSeen", 
    "isPostProgressionChapter", 
    "long", 
    "makeHtmlString", 
    "prbDispatcherProperty", 
    "prbInvitesProperty", 
    "proto_getter", 
    "ranked_helpers", 
    "registerNotificationsActionsHandlers", 
    "shared_events", 
    "showAcceptClanInviteDialog", 
    "showAdvancedAchievementsCatalogView", 
    "showAdvancedAchievementsView", 
    "showBanWindow", 
    "showBarracks", 
    "showBattleMatters", 
    "showBattlePass", 
    "showBlueprintsSalePage", 
    "showChallenges", 
    "showCollectionAwardsWindow", 
    "showCollectionWindow", 
    "showCollectionsMainPage", 
    "showCrewPostProgressionView", 
    "showDelayedReward", 
    "showEpicBattlesAfterBattleWindow", 
    "showExchangeFreeXPWindow", 
    "showExchangeGoldWindow", 
    "showMissionsMapboxProgression", 
    "showPenaltyWindow", 
    "showPersonalMission", 
    "showPersonalMissionMainWindow", 
    "showPetStorageView", 
    "showPrestigeOnboardingWindow", 
    "showPrestigeVehicleStats", 
    "showProgressiveRewardWindow", 
    "showRankedYearAwardWindow", 
    "showSeniorityVehicleSelectionFlow", 
    "showShop", 
    "showSteamConfirmEmailOverlay", 
    "showSubscriptionsPage", 
    "showTrophiesView", 
    "showWarningWindow", 
    "showWinbackSelectRewardView", 
    "typing", 
    "webApiCollection", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers.AdvancedAchievementButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CATALOG", 
    "DOG_TAG_PREVIEW", 
    "GOBLET", 
    "MORE_REWARDS", 
    "TO_ACHIEVEMENT", 
    "TO_RECEIVED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### notification.actions_handlers.AdvancedAchievementButtons._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.AdvancedAchievementButtons"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### notification.actions_handlers.ClanRulesHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Social Features and Communication

### notification.actions_handlers.ClanRulesHandler.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ClanRulesHandler"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Social Features and Communication

### notification.actions_handlers.ClanRulesHandler.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ClanRulesHandler"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Social Features and Communication

### notification.actions_handlers.ClanRulesHandler.handleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ClanRulesHandler"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Social Features and Communication

### notification.actions_handlers.DeclinePrbInviteHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction", 
    "prbInvites"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### notification.actions_handlers.DeclinePrbInviteHandler.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.DeclinePrbInviteHandler"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### notification.actions_handlers.DeclinePrbInviteHandler.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.DeclinePrbInviteHandler"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### notification.actions_handlers.DeclinePrbInviteHandler.handleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.DeclinePrbInviteHandler"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### notification.actions_handlers.DeclinePrbInviteHandler.prbInvites

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.DeclinePrbInviteHandler"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### notification.actions_handlers.IBattlePassController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 114, 
  "attribute_names": [
    "activateChapter", 
    "canChooseAnyReward", 
    "getAwardsInterval", 
    "getBattlePassCost", 
    "getChapterConfig", 
    "getChapterExpiration", 
    "getChapterIDs", 
    "getChapterIndex", 
    "getChapterLevelInterval", 
    "getChapterRemainingTime", 
    "getChapterStarterPack", 
    "getChapterState", 
    "getChapterStyleProgress", 
    "getChapterToTankmenScreen", 
    "getCompletedCyclesCount", 
    "getCurrentChapterID", 
    "getCurrentCollectionId", 
    "getCurrentLevel", 
    "getCurrentLevelWithPostProgress", 
    "getExtraChapterIDs", 
    "getFinalOfferTime", 
    "getFinalOfferTimeLeft", 
    "getFreeFinalRewardTypes", 
    "getFreePoints", 
    "getFullChapterPoints", 
    "getHolidayChapterID", 
    "getLevelByPoints", 
    "getLevelInChapter", 
    "getLevelPoints", 
    "getLevelProgression", 
    "getLevelsConfig", 
    "getMainChapterIDs", 
    "getMaxLevelInChapter", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardsIter", 
    "getPackedAwardsInterval", 
    "getPaidFinalRewardTypes", 
    "getPerBattlePoints", 
    "getPerBattleRoyalePoints", 
    "getPointsDiffForVehicle", 
    "getPointsInChapter", 
    "getPostProgressionChapterID", 
    "getProgressionByPoints", 
    "getRegularChapterIDs", 
    "getRewardLogic", 
    "getRewardTypes", 
    "getSeasonFinishTime", 
    "getSeasonID", 
    "getSeasonNum", 
    "getSeasonStartTime", 
    "getSeasonTimeLeft", 
    "getSingleAward", 
    "getSpecialTankmen", 
    "getSpecialVehicleCapBonus", 
    "getSpecialVehicles", 
    "getState", 
    "getStylesConfig", 
    "getSupportedArenaBonusTypes", 
    "getTankmenEntitlements", 
    "getTankmenScreenID", 
    "getTankmenScreens", 
    "getVehicleCapBonus", 
    "getVehicleProgression", 
    "getVisibleGameModes", 
    "hasActiveChapter", 
    "hasAnyOfferGiftToken", 
    "hasExtra", 
    "hasMaxPointsOnVehicle", 
    "isActive", 
    "isAllMainChaptersBought", 
    "isBought", 
    "isChapterActive", 
    "isChapterCompleted", 
    "isChapterExists", 
    "isChooseRewardEnabled", 
    "isCompleted", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isFinalLevel", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isNeedToTakeReward", 
    "isOfferEnabled", 
    "isPaused", 
    "isPostProgressionActive", 
    "isProgressionOnVehiclePossible", 
    "isRareLevel", 
    "isRegularProgressionCompleted", 
    "isSeasonFinished", 
    "isSeasonStarted", 
    "isSpecialVehicle", 
    "isValidBattleType", 
    "isVisible", 
    "isVoicedTankman", 
    "onBattlePassIsBought", 
    "onBattlePassSettingsChange", 
    "onChapterChanged", 
    "onEntitlementCacheUpdated", 
    "onExtraChapterExpired", 
    "onFinalRewardStateChange", 
    "onLevelUp", 
    "onOffersUpdated", 
    "onPointsUpdated", 
    "onRewardSelectChange", 
    "onSeasonStateChanged", 
    "onSelectTokenUpdated", 
    "onVehiclesPointsUpdated", 
    "replaceOfferByReward", 
    "takeAllRewards", 
    "takeRewardForLevel", 
    "tankmenCacheUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Progression and Economy

### notification.actions_handlers.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Resources and Configuration

### notification.actions_handlers.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Events and Handlers

### notification.actions_handlers.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### notification.actions_handlers.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Localization and Text

### notification.actions_handlers.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Progression and Economy

### notification.actions_handlers.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Progression and Economy

### notification.actions_handlers.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Resources and Configuration

### notification.actions_handlers.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Progression and Economy

### notification.actions_handlers.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Progression and Economy

### notification.actions_handlers.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Progression and Economy

### notification.actions_handlers.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Progression and Economy

### notification.actions_handlers.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Progression and Economy

### notification.actions_handlers.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Progression and Economy

### notification.actions_handlers.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Progression and Economy

### notification.actions_handlers.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Events and Handlers

### notification.actions_handlers.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### notification.actions_handlers.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### notification.actions_handlers.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Progression and Economy

### notification.actions_handlers.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Events and Handlers

### notification.actions_handlers.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Progression and Economy

### notification.actions_handlers.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components, Events and Handlers

### notification.actions_handlers.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Progression and Economy

### notification.actions_handlers.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Progression and Economy

### notification.actions_handlers.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Progression and Economy

### notification.actions_handlers.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Progression and Economy

### notification.actions_handlers.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Entities and Components, Events and Handlers

### notification.actions_handlers.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Progression and Economy

### notification.actions_handlers.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Progression and Economy

### notification.actions_handlers.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Progression and Economy

### notification.actions_handlers.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattleResultsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Events and Handlers, Social Features and Communication, Vehicles

### notification.actions_handlers.IBattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Crew and Skills, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

**Additional Topics:** Events and Handlers, Battle Logic, Social Features and Communication

### notification.actions_handlers.IBattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Events and Handlers, Missions and Objectives

### notification.actions_handlers.IBattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Events and Handlers, Missions and Objectives

### notification.actions_handlers.IBattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IBattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Events and Handlers, Social Features and Communication

### notification.actions_handlers.ILootBoxSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "eventNames", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onBoxesAvailabilityChanged", 
    "onBoxesConfigUpdated", 
    "onBoxesCountChanged", 
    "onBoxesInfoUpdated", 
    "onBoxesUpdated", 
    "onStatusChanged", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, Platform and System Integration, Social Features and Communication

### notification.actions_handlers.ILootBoxSystemController.eventNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

**Additional Topics:** Events and Handlers, Entities and Components, Platform and System Integration, Social Features and Communication

### notification.actions_handlers.ILootBoxSystemController.getActiveBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Platform and System Integration, Social Features and Communication

### notification.actions_handlers.ILootBoxSystemController.getActiveEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

**Additional Topics:** Events and Handlers, Entities and Components, Platform and System Integration, Social Features and Communication

### notification.actions_handlers.ILootBoxSystemController.getActiveTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Platform and System Integration, Social Features and Communication

### notification.actions_handlers.ILootBoxSystemController.getBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Platform and System Integration, Social Features and Communication

### notification.actions_handlers.ILootBoxSystemController.getBoxInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Platform and System Integration, Social Features and Communication

### notification.actions_handlers.ILootBoxSystemController.getBoxInfoByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Platform and System Integration, Social Features and Communication

### notification.actions_handlers.ILootBoxSystemController.getBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Platform and System Integration, Social Features and Communication

### notification.actions_handlers.ILootBoxSystemController.getBoxesCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Platform and System Integration, Social Features and Communication

### notification.actions_handlers.ILootBoxSystemController.getBoxesCountToGuaranteed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Platform and System Integration, Social Features and Communication

### notification.actions_handlers.ILootBoxSystemController.getBoxesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Platform and System Integration, Social Features and Communication

### notification.actions_handlers.ILootBoxSystemController.getBoxesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Platform and System Integration, Social Features and Communication

### notification.actions_handlers.ILootBoxSystemController.getBoxesPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Platform and System Integration, Social Features and Communication

### notification.actions_handlers.ILootBoxSystemController.getPendingRerollRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Platform and System Integration, Progression and Economy

### notification.actions_handlers.ILootBoxSystemController.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Platform and System Integration, Social Features and Communication

### notification.actions_handlers.ILootBoxSystemController.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Events and Handlers, Platform and System Integration

### notification.actions_handlers.ILootBoxSystemController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Platform and System Integration, Social Features and Communication

### notification.actions_handlers.ILootBoxSystemController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Platform and System Integration, Social Features and Communication

### notification.actions_handlers.ILootBoxSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Platform and System Integration, Social Features and Communication

### notification.actions_handlers.ILootBoxSystemController.isEnoughMoneyForReroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, box)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Platform and System Integration, Social Features and Communication

### notification.actions_handlers.ILootBoxSystemController.isLootBoxesAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Platform and System Integration, Social Features and Communication

### notification.actions_handlers.ILootBoxSystemController.mainEntryPoint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Platform and System Integration, Social Features and Communication

### notification.actions_handlers.ILootBoxSystemController.resetStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Events and Handlers, Platform and System Integration

### notification.actions_handlers.ILootBoxSystemController.setSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Platform and System Integration, Social Features and Communication

### notification.actions_handlers.ILootBoxSystemController.useStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Platform and System Integration, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController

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

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController.claimReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Missions and Objectives, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Resources and Configuration, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController.getCategoryForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Missions and Objectives, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController.getSACoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController.getSeniorityLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (completedQuests, regexp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController.getTestGroupForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Missions and Objectives, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Missions and Objectives, Progression and Economy

### notification.actions_handlers.ISeniorityAwardsController.getVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController.getVehiclesForSelectionCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Vehicles

### notification.actions_handlers.ISeniorityAwardsController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController.isEligibleToReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController.isEntryPointEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController.isNeedToShowRewardNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController.isNotificationBlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController.isNotificationClockOn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController.isRewardReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController.isVehicleSelectionAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Vehicles

### notification.actions_handlers.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Missions and Objectives, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController.markRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController.maxCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController.pendingReminderTimestamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController.rewardCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Progression and Economy, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController.showRewardHangarNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Hangar and Garage, Progression and Economy

### notification.actions_handlers.ISeniorityAwardsController.testGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Missions and Objectives, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Missions and Objectives, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController.vehicleSelectionToken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Vehicles

### notification.actions_handlers.ISeniorityAwardsController.yearTier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.ISeniorityAwardsController.yearsInGame

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IWebController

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

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IWebController"
}

**Additional Topics:** Events and Handlers, Entities and Components, Social Features and Communication

### notification.actions_handlers.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, Missions and Objectives

### notification.actions_handlers.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Security and Validation, Social Features and Communication

### notification.actions_handlers.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IWebController"
}

**Additional Topics:** Events and Handlers, Entities and Components, Social Features and Communication

### notification.actions_handlers.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, Missions and Objectives

### notification.actions_handlers.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, Missions and Objectives

### notification.actions_handlers.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IWinbackController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "getQuestIdx", 
    "getQuestType", 
    "getWinbackBattlesCountLeft", 
    "hasWinbackOfferToken", 
    "isEnabled", 
    "isFinished", 
    "isModeAvailable", 
    "isProgressionAvailable", 
    "isPromoEnabled", 
    "isWinbackOfferToken", 
    "isWinbackQuest", 
    "onConfigUpdated", 
    "onStateUpdated", 
    "parseOfferToken", 
    "winbackConfig", 
    "winbackPromoURL", 
    "winbackQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IWinbackController.getQuestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IWinbackController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Missions and Objectives, Social Features and Communication

### notification.actions_handlers.IWinbackController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IWinbackController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.IWinbackController.isWinbackOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IWinbackController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Store and Purchases

### notification.actions_handlers.IWinbackController.parseOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.IWinbackController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication, Store and Purchases

### notification.actions_handlers.IWinbackController.winbackPromoURL

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.IWinbackController"
}

**Additional Topics:** Entities and Components, Events and Handlers, Social Features and Communication

### notification.actions_handlers.NOTIFICATION_BUTTON_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT", 
    "ENABLED", 
    "HIDDEN", 
    "VISIBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers.NOTIFICATION_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "ADVENT_CALENDAR_DOORS_AVAILABLE", 
    "AUCTION_STAGE_FINISH", 
    "AUCTION_STAGE_START", 
    "BATTLE_MATTERS_TASK_REMINDER", 
    "BATTLE_PASS_SWITCH_CHAPTER_REMINDER", 
    "CHALLENGES_REMINDER", 
    "CHALLENGES_START", 
    "CLAN_APP", 
    "CLAN_APPS", 
    "CLAN_APP_ACTION", 
    "CLAN_INVITE", 
    "CLAN_INVITES", 
    "CLAN_INVITE_ACTION", 
    "COLLECTIONS_ENTRY", 
    "COLLECTIONS_RENEW", 
    "COMP7_OFFER_TOKENS", 
    "EMAIL_CONFIRMATION_REMINDER", 
    "EXCHANGE_RATE_GOLD_DISCOUNT", 
    "EXCHANGE_RATE_XP_DISCOUNT", 
    "FREE_XP_VEHICLE_OBTAINED", 
    "FRIENDSHIP_RQ", 
    "HO_FRIEND_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_FRIEND_RESOURCE_REMINDER", 
    "HO_MARKETPLACE_AVAILABLE", 
    "HO_NO_FRIENDS_REMINDER", 
    "HO_RESOURCE_REMINDER", 
    "HO_SACK_OWNER_REMINDER", 
    "INVITE", 
    "MESSAGE", 
    "MISSING_EVENTS", 
    "OPEN_BUNDLE_ENTRY", 
    "OTG_REWARD_AVAILABLE", 
    "PRESTIGE_FIRST_ENTRY", 
    "PROGRESSIVE_REWARD", 
    "RANGE", 
    "RECRUIT_REMINDER", 
    "RESOURCE_WELL_START", 
    "SENIORITY_AWARDS_QUEST", 
    "SENIORITY_AWARDS_TOKENS", 
    "SENIORITY_AWARDS_VEHICLE_SELECTION", 
    "UNDEFINED", 
    "VEH_SKILL_TREE_PERK_AVAILABLE", 
    "WGNC_POP_UP", 
    "WINBACK_SELECTABLE_REWARD_AVAILABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers.NavigationDisabledActionHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_NavigationDisabledActionHandler__showMessage", 
    "_canNavigate", 
    "doAction", 
    "handleAction", 
    "prbDispatcher"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers.NavigationDisabledActionHandler._NavigationDisabledActionHandler__showMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.NavigationDisabledActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers.NavigationDisabledActionHandler._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.NavigationDisabledActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers.NavigationDisabledActionHandler.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.NavigationDisabledActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers.NavigationDisabledActionHandler.handleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.NavigationDisabledActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers.NavigationDisabledActionHandler.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.NavigationDisabledActionHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers.OpenCustomizationHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction", 
    "service"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### notification.actions_handlers.OpenCustomizationHandler.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.OpenCustomizationHandler"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### notification.actions_handlers.OpenCustomizationHandler.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.OpenCustomizationHandler"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### notification.actions_handlers.OpenCustomizationHandler.handleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.OpenCustomizationHandler"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, Hangar and Garage, Social Features and Communication

### notification.actions_handlers.OpenPersonalMissionHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

**Additional Topics:** Missions and Objectives, Events and Handlers, Social Features and Communication

### notification.actions_handlers.OpenPersonalMissionHandler.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.OpenPersonalMissionHandler"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, Social Features and Communication

### notification.actions_handlers.OpenPersonalMissionHandler.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.OpenPersonalMissionHandler"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, Social Features and Communication

### notification.actions_handlers.OpenPersonalMissionHandler.handleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.OpenPersonalMissionHandler"
}

**Additional Topics:** Missions and Objectives, Events and Handlers, Social Features and Communication

### notification.actions_handlers.OpenPollHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_OpenPollHandler__doOpen", 
    "browserCtrl", 
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers.OpenPollHandler._OpenPollHandler__doOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.OpenPollHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers.OpenPollHandler.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.OpenPollHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers.OpenPollHandler.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.OpenPollHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers.OpenPollHandler.handleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.OpenPollHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Events and Handlers, Social Features and Communication

### notification.actions_handlers.QUESTS_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "BATTLE_MATTERS_VIEW_LINKAGE", 
    "BATTLE_MATTERS_VIEW_PY_ALIAS", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_LINKAGE", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_PY_ALIAS", 
    "EMPTY", 
    "FALLOUT_TILE_CHAINS_VIEW_ALIAS", 
    "FIRST_RUN", 
    "FREE_SLOTS_AND_FREE_QUESTS", 
    "LIVE_OPS_WEB_EVENTS_VIEW_LINKAGE", 
    "LIVE_OPS_WEB_EVENTS_VIEW_PY_ALIAS", 
    "MAPBOX_VIEW_LINKAGE", 
    "MAPBOX_VIEW_PY_ALIAS", 
    "MISSIONS_CATEGORIES_VIEW_LINKAGE", 
    "MISSIONS_CATEGORIES_VIEW_PY_ALIAS", 
    "MISSIONS_EVENT_BOARDS_BODY_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_CARD_RENDERER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_HEADER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_PY_ALIAS", 
    "MISSIONS_FILTER_POPOVER_ALIAS", 
    "MISSIONS_GOLD_HEADER_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_PY_ALIAS", 
    "MISSIONS_MARATHON_VIEW_LINKAGE", 
    "MISSIONS_MARATHON_VIEW_PY_ALIAS", 
    "MISSIONS_PREMIUM_BODY_LINKAGE", 
    "MISSIONS_PREMIUM_HEADER_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_PY_ALIAS", 
    "MISSIONS_TOKEN_POPOVER_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_LINKAGE", 
    "MISSIONS_VIEW_PY_ALIASES", 
    "MISSION_CARD_RENDERER_LINKAGE", 
    "MISSION_PACK_CATEGORY_HEADER_LINKAGE", 
    "MISSION_PACK_CURRENT_VEHICLE_HEADER_LINKAGE", 
    "MISSION_PACK_MARATHON_BODY_LINKAGE", 
    "MISSION_PACK_MARATHON_HEADER_LINKAGE", 
    "NEED_RECEIVED_AWARD", 
    "RENDERER_TYPE_BLOCK_TITLE", 
    "RENDERER_TYPE_QUEST", 
    "SEASON_VIEW_TAB_FALLOUT", 
    "SEASON_VIEW_TAB_RANDOM", 
    "SLOTS_COUNT", 
    "VEHICLE_SELECTOR_CAROUSEL_ALIAS", 
    "VEHICLE_SELECTOR_CAROUSEL_LINKAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Missions and Objectives, Social Features and Communication

### notification.actions_handlers.SelectBattleRoyaleMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "battleRoyale", 
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Events and Handlers, Social Features and Communication

### notification.actions_handlers.SelectBattleRoyaleMode.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.SelectBattleRoyaleMode"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Events and Handlers, Social Features and Communication

### notification.actions_handlers.SelectBattleRoyaleMode.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.SelectBattleRoyaleMode"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Events and Handlers, Social Features and Communication

### notification.actions_handlers.SelectBattleRoyaleMode.handleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.SelectBattleRoyaleMode"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Events and Handlers, Social Features and Communication

### notification.actions_handlers.ShowRankedBattlePageHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ShowRankedBattlePageHandler__rankedController", 
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Events and Handlers, Social Features and Communication

### notification.actions_handlers.ShowRankedBattlePageHandler.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ShowRankedBattlePageHandler"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Events and Handlers, Social Features and Communication

### notification.actions_handlers.ShowRankedBattlePageHandler.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ShowRankedBattlePageHandler"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Events and Handlers, Social Features and Communication

### notification.actions_handlers.ShowRankedBattlePageHandler.handleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ShowRankedBattlePageHandler"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Events and Handlers, Social Features and Communication

### notification.actions_handlers.VIEW_ALIAS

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

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### notification.actions_handlers.VehicleSelectionNotificationLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "handleClickAction", 
    "handleDisplayedAction"
  ], 
  "bases": [
    "uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger"
  ]
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Social Features and Communication, Vehicles

### notification.actions_handlers.VehicleSelectionNotificationLogger.handleClickAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.VehicleSelectionNotificationLogger"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Social Features and Communication, Vehicles

### notification.actions_handlers.VehicleSelectionNotificationLogger.handleDisplayedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.VehicleSelectionNotificationLogger"
}

**Additional Topics:** Events and Handlers, Logging and Diagnostics, Social Features and Communication, Vehicles

### notification.actions_handlers.ViewID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AUTOOPEN", 
    "INFO", 
    "INTRO", 
    "MAIN", 
    "SHOP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### notification.actions_handlers.ViewID._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.ViewID"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### notification.actions_handlers.Views

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_ViewsResolver__loaders", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.lootbox_system.base.common._ViewsResolver"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### notification.actions_handlers.WGNCActionsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_WGNCActionsHandler__showMessage", 
    "_canNavigate", 
    "getNotType", 
    "handleAction", 
    "prbDispatcher"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers.WGNCActionsHandler._WGNCActionsHandler__showMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.WGNCActionsHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers.WGNCActionsHandler._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.WGNCActionsHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers.WGNCActionsHandler.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.WGNCActionsHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers.WGNCActionsHandler.handleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers.WGNCActionsHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers.WGNCActionsHandler.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.actions_handlers.WGNCActionsHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers._AcceptClanInviteHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers._ClanInviteHandler"
  ]
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Events and Handlers

### notification.actions_handlers._AcceptClanInviteHandler.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._AcceptClanInviteHandler"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Events and Handlers

### notification.actions_handlers._AcceptClanInviteHandler.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._AcceptClanInviteHandler"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Events and Handlers

### notification.actions_handlers._AcceptClanInviteHandler.handleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._AcceptClanInviteHandler"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Events and Handlers

### notification.actions_handlers._ClanAppHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getAccountID", 
    "_getApplicationID", 
    "clanCtrl"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Social Features and Communication

### notification.actions_handlers._ClanAppHandler._getAccountID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._ClanAppHandler"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Social Features and Communication

### notification.actions_handlers._ClanAppHandler._getApplicationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._ClanAppHandler"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Social Features and Communication

### notification.actions_handlers._DeclineClanAppHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers._ClanAppHandler"
  ]
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Social Features and Communication

### notification.actions_handlers._DeclineClanAppHandler.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._DeclineClanAppHandler"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Social Features and Communication

### notification.actions_handlers._DeclineClanAppHandler.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._DeclineClanAppHandler"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Social Features and Communication

### notification.actions_handlers._DeclineClanAppHandler.handleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._DeclineClanAppHandler"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Social Features and Communication

### notification.actions_handlers._DeclineClanInviteHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers._ClanInviteHandler"
  ]
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Events and Handlers

### notification.actions_handlers._DeclineClanInviteHandler.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._DeclineClanInviteHandler"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Events and Handlers

### notification.actions_handlers._DeclineClanInviteHandler.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._DeclineClanInviteHandler"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Events and Handlers

### notification.actions_handlers._DeclineClanInviteHandler.handleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._DeclineClanInviteHandler"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Events and Handlers

### notification.actions_handlers._LootBoxesAutoOpenHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers._LootBoxesAutoOpenHandler.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._LootBoxesAutoOpenHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers._LootBoxesAutoOpenHandler.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._LootBoxesAutoOpenHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers._LootBoxesAutoOpenHandler.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._LootBoxesAutoOpenHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers._OpenBattlePassChapterChoiceView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Social Features and Communication

### notification.actions_handlers._OpenBattlePassChapterChoiceView.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._OpenBattlePassChapterChoiceView"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Social Features and Communication

### notification.actions_handlers._OpenBattlePassChapterChoiceView.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._OpenBattlePassChapterChoiceView"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Social Features and Communication

### notification.actions_handlers._OpenBattlePassChapterChoiceView.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._OpenBattlePassChapterChoiceView"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Social Features and Communication

### notification.actions_handlers._OpenBattlePassProgressionView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_OpenBattlePassProgressionView__battlePass", 
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Progression and Economy

### notification.actions_handlers._OpenBattlePassProgressionView.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._OpenBattlePassProgressionView"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Progression and Economy

### notification.actions_handlers._OpenBattlePassProgressionView.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._OpenBattlePassProgressionView"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Progression and Economy

### notification.actions_handlers._OpenBattlePassProgressionView.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._OpenBattlePassProgressionView"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Progression and Economy

### notification.actions_handlers._OpenCollectionRenewHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_OpenCollectionRenewHandler__collections", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers._OpenCollectionHandler"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers._OpenCollectionRenewHandler.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._OpenCollectionRenewHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers._OpenCollectionRenewHandler.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._OpenCollectionRenewHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers._OpenCollectionRewardHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_OpenCollectionRewardHandler__collections", 
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### notification.actions_handlers._OpenCollectionRewardHandler.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._OpenCollectionRewardHandler"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### notification.actions_handlers._OpenCollectionRewardHandler.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._OpenCollectionRewardHandler"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### notification.actions_handlers._OpenCollectionRewardHandler.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._OpenCollectionRewardHandler"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### notification.actions_handlers._OpenDelayedReward

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication, Timers and Scheduling

### notification.actions_handlers._OpenDelayedReward.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._OpenDelayedReward"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication, Timers and Scheduling

### notification.actions_handlers._OpenDelayedReward.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._OpenDelayedReward"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication, Timers and Scheduling

### notification.actions_handlers._OpenDelayedReward.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._OpenDelayedReward"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication, Timers and Scheduling

### notification.actions_handlers._OpenGoldExchangeWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### notification.actions_handlers._OpenGoldExchangeWindow.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._OpenGoldExchangeWindow"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### notification.actions_handlers._OpenGoldExchangeWindow.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._OpenGoldExchangeWindow"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### notification.actions_handlers._OpenGoldExchangeWindow.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._OpenGoldExchangeWindow"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### notification.actions_handlers._OpenIntegratedAuctionStart

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers._OpenIntegratedAuction"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers._OpenIntegratedAuctionStart.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._OpenIntegratedAuctionStart"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers._OpenIntegratedAuctionStart.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._OpenIntegratedAuctionStart"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers._OpenLootBoxSystemHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_lootBoxes", 
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Social Features and Communication

### notification.actions_handlers._OpenLootBoxSystemHandler.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._OpenLootBoxSystemHandler"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Social Features and Communication

### notification.actions_handlers._OpenLootBoxSystemHandler.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._OpenLootBoxSystemHandler"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Social Features and Communication

### notification.actions_handlers._OpenLootBoxSystemHandler.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._OpenLootBoxSystemHandler"
}

**Additional Topics:** Events and Handlers, Platform and System Integration, Social Features and Communication

### notification.actions_handlers._OpenLootBoxesHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers._OpenLootBoxesHandler.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._OpenLootBoxesHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers._OpenLootBoxesHandler.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._OpenLootBoxesHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers._OpenLootBoxesHandler.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._OpenLootBoxesHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers._OpenPersonalReservesHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers._OpenPersonalReservesHandler.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._OpenPersonalReservesHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers._OpenPersonalReservesHandler.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._OpenPersonalReservesHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers._OpenPersonalReservesHandler.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._OpenPersonalReservesHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers._ShowArenaResultHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_showI18nMessage", 
    "_showWindow", 
    "_updateNotification", 
    "getNotType", 
    "handleAction", 
    "proto"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler"
  ]
}

**Additional Topics:** Battle Logic, Events and Handlers, Social Features and Communication

### notification.actions_handlers._ShowArenaResultHandler._showI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, msgType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._ShowArenaResultHandler"
}

**Additional Topics:** Battle Logic, Events and Handlers, Social Features and Communication

### notification.actions_handlers._ShowArenaResultHandler._showWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notification, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._ShowArenaResultHandler"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Social Features and Communication

### notification.actions_handlers._ShowArenaResultHandler._updateNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._ShowArenaResultHandler"
}

**Additional Topics:** Battle Logic, Events and Handlers, Social Features and Communication

### notification.actions_handlers._ShowArenaResultHandler.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._ShowArenaResultHandler"
}

**Additional Topics:** Battle Logic, Events and Handlers, Social Features and Communication

### notification.actions_handlers._ShowArenaResultHandler.handleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.actions_handlers._ShowArenaResultHandler"
}

**Additional Topics:** Battle Logic, Events and Handlers, Social Features and Communication

### notification.actions_handlers.crewBooksViewedCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Social Features and Communication

### notification.actions_handlers.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers.g_preDefinedHosts

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    {
      "name": "onCsisQueryComplete", 
      "type": "Event.Event"
    }, 
    {
      "name": "_hosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__pingRequester", 
      "type": "predefined_hosts._PingRequester"
    }, 
    {
      "name": "_isDataLoaded", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_PreDefinedHostList__csisAction", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_urlMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__autoLoginQueryState", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onCsisQueryStart", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__recommended", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__csisResponse", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__csisUrl", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_PreDefinedHostList__csisCallbackID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_nameMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__lastRoamingHosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_peripheryMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "onPingPerformed", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__availablePeripheriesByRoutingGroup", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__queryCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_PreDefinedHostList__lastCsisUpdateTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_isCSISQueryInProgress", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "predefined_hosts._PreDefinedHostList"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers.getWotPlusShopUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### notification.actions_handlers.isExtraChapterSeen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### notification.actions_handlers.showCollectionWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### notification.actions_handlers.showExchangeFreeXPWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### notification.actions_handlers.showPenaltyWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### notification.actions_handlers.showPersonalMission

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (missionID=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Events and Handlers, Social Features and Communication

### notification.actions_handlers.showPetStorageView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### notification.actions_handlers.showRankedYearAwardWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface, Social Features and Communication

### notification.actions_handlers.showShop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Store and Purchases

### notification.actions_handlers.showTrophiesView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (closeCallback, parentScreen, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### notification.actions_handlers.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Social Features and Communication

## Relationships

- notification.actions_handlers.ISeniorityAwardsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.actions_handlers.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.actions_handlers.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_METHOD** -> notification.actions_handlers.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.actions_handlers.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_METHOD** -> notification.actions_handlers.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.actions_handlers.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.actions_handlers.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.actions_handlers.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.actions_handlers.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.actions_handlers.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.actions_handlers.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.actions_handlers.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.actions_handlers.ISeniorityAwardsController.config (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_METHOD** -> notification.actions_handlers.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.actions_handlers.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_METHOD** -> notification.actions_handlers.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.actions_handlers.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.actions_handlers.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_METHOD** -> notification.actions_handlers.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_METHOD** -> notification.actions_handlers.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_METHOD** -> notification.actions_handlers.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.actions_handlers.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.actions_handlers.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.actions_handlers.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.actions_handlers.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_METHOD** -> notification.actions_handlers.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_METHOD** -> notification.actions_handlers.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.actions_handlers.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.actions_handlers.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.actions_handlers.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.actions_handlers.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.actions_handlers.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.actions_handlers.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_PROPERTY** -> notification.actions_handlers.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- notification.actions_handlers.ISeniorityAwardsController - **DECLARES_METHOD** -> notification.actions_handlers.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.isDisabled (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.hasExtra (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getSeasonID (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getChapterIDs (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.isEnabled (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.activateChapter (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getStylesConfig (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getRewardLogic (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getChapterState (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.takeAllRewards (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getSeasonNum (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getChapterIndex (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.isPaused (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getFreePoints (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.isRareLevel (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getState (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.isChapterExists (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getLevelProgression (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getLevelPoints (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.isFinalLevel (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getChapterConfig (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getSingleAward (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.isCompleted (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.isValidBattleType (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.isHoliday (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.isExtraChapter (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.isActive (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.isBought (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.isChapterActive (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.isVisible (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- notification.actions_handlers.IBattlePassController - **DECLARES_METHOD** -> notification.actions_handlers.IBattlePassController.getRewardTypes (Runtime class dictionary)
- notification.actions_handlers.ViewID - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- notification.actions_handlers.ViewID - **INHERITS** -> enum.Enum (Runtime class __bases__)
- notification.actions_handlers.ViewID - **DECLARES_METHOD** -> notification.actions_handlers.ViewID._member_type_ (Runtime class dictionary)
- notification.actions_handlers._OpenDelayedReward - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenDelayedReward - **DECLARES_METHOD** -> notification.actions_handlers._OpenDelayedReward.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenDelayedReward - **DECLARES_METHOD** -> notification.actions_handlers._OpenDelayedReward.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenDelayedReward - **DECLARES_METHOD** -> notification.actions_handlers._OpenDelayedReward.getNotType (Runtime class dictionary)
- notification.actions_handlers._LootBoxesAutoOpenHandler - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._LootBoxesAutoOpenHandler - **DECLARES_METHOD** -> notification.actions_handlers._LootBoxesAutoOpenHandler.doAction (Runtime class dictionary)
- notification.actions_handlers._LootBoxesAutoOpenHandler - **DECLARES_METHOD** -> notification.actions_handlers._LootBoxesAutoOpenHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._LootBoxesAutoOpenHandler - **DECLARES_METHOD** -> notification.actions_handlers._LootBoxesAutoOpenHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.QUESTS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.ILootBoxSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.actions_handlers.ILootBoxSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ILootBoxSystemController.useStats (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController - **DECLARES_PROPERTY** -> notification.actions_handlers.ILootBoxSystemController.eventNames (Runtime property descriptor)
- notification.actions_handlers.ILootBoxSystemController - **DECLARES_PROPERTY** -> notification.actions_handlers.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- notification.actions_handlers.ILootBoxSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ILootBoxSystemController.setSetting (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ILootBoxSystemController.getSetting (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ILootBoxSystemController.isActive (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController - **DECLARES_PROPERTY** -> notification.actions_handlers.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- notification.actions_handlers.ILootBoxSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ILootBoxSystemController.getBox (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- notification.actions_handlers.ILootBoxSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- notification.actions_handlers - **EXPOSES_RUNTIME_INSTANCE** -> gui.lootbox_system.base.common._ViewsResolver (Instance found in module global namespace)
- notification.actions_handlers._DeclineClanAppHandler - **INHERITS** -> notification.actions_handlers._ClanAppHandler (Runtime class __bases__)
- notification.actions_handlers._DeclineClanAppHandler - **DECLARES_METHOD** -> notification.actions_handlers._DeclineClanAppHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._DeclineClanAppHandler - **DECLARES_METHOD** -> notification.actions_handlers._DeclineClanAppHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers._DeclineClanAppHandler - **DECLARES_METHOD** -> notification.actions_handlers._DeclineClanAppHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.ClanRulesHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.ClanRulesHandler - **DECLARES_METHOD** -> notification.actions_handlers.ClanRulesHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.ClanRulesHandler - **DECLARES_METHOD** -> notification.actions_handlers.ClanRulesHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.ClanRulesHandler - **DECLARES_METHOD** -> notification.actions_handlers.ClanRulesHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.ShowRankedBattlePageHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.ShowRankedBattlePageHandler - **DECLARES_METHOD** -> notification.actions_handlers.ShowRankedBattlePageHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.ShowRankedBattlePageHandler - **DECLARES_METHOD** -> notification.actions_handlers.ShowRankedBattlePageHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.ShowRankedBattlePageHandler - **DECLARES_METHOD** -> notification.actions_handlers.ShowRankedBattlePageHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenLootBoxSystemHandler - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenLootBoxSystemHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenLootBoxSystemHandler.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenLootBoxSystemHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenLootBoxSystemHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenLootBoxSystemHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenLootBoxSystemHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.WGNCActionsHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.WGNCActionsHandler - **DECLARES_METHOD** -> notification.actions_handlers.WGNCActionsHandler._canNavigate (Runtime class dictionary)
- notification.actions_handlers.WGNCActionsHandler - **DECLARES_METHOD** -> notification.actions_handlers.WGNCActionsHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.WGNCActionsHandler - **DECLARES_METHOD** -> notification.actions_handlers.WGNCActionsHandler._WGNCActionsHandler__showMessage (Runtime class dictionary)
- notification.actions_handlers.WGNCActionsHandler - **DECLARES_METHOD** -> notification.actions_handlers.WGNCActionsHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.WGNCActionsHandler - **DECLARES_PROPERTY** -> notification.actions_handlers.WGNCActionsHandler.prbDispatcher (Runtime property descriptor)
- notification.actions_handlers.OpenPersonalMissionHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.OpenPersonalMissionHandler - **DECLARES_METHOD** -> notification.actions_handlers.OpenPersonalMissionHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.OpenPersonalMissionHandler - **DECLARES_METHOD** -> notification.actions_handlers.OpenPersonalMissionHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.OpenPersonalMissionHandler - **DECLARES_METHOD** -> notification.actions_handlers.OpenPersonalMissionHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- notification.actions_handlers._OpenCollectionRewardHandler - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenCollectionRewardHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenCollectionRewardHandler.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenCollectionRewardHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenCollectionRewardHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenCollectionRewardHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenCollectionRewardHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- notification.actions_handlers._DeclineClanInviteHandler - **INHERITS** -> notification.actions_handlers._ClanInviteHandler (Runtime class __bases__)
- notification.actions_handlers._DeclineClanInviteHandler - **DECLARES_METHOD** -> notification.actions_handlers._DeclineClanInviteHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._DeclineClanInviteHandler - **DECLARES_METHOD** -> notification.actions_handlers._DeclineClanInviteHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers._DeclineClanInviteHandler - **DECLARES_METHOD** -> notification.actions_handlers._DeclineClanInviteHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenBattlePassProgressionView - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenBattlePassProgressionView - **DECLARES_METHOD** -> notification.actions_handlers._OpenBattlePassProgressionView.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenBattlePassProgressionView - **DECLARES_METHOD** -> notification.actions_handlers._OpenBattlePassProgressionView.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenBattlePassProgressionView - **DECLARES_METHOD** -> notification.actions_handlers._OpenBattlePassProgressionView.getNotType (Runtime class dictionary)
- notification.actions_handlers.NavigationDisabledActionHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.NavigationDisabledActionHandler - **DECLARES_METHOD** -> notification.actions_handlers.NavigationDisabledActionHandler.doAction (Runtime class dictionary)
- notification.actions_handlers.NavigationDisabledActionHandler - **DECLARES_METHOD** -> notification.actions_handlers.NavigationDisabledActionHandler._canNavigate (Runtime class dictionary)
- notification.actions_handlers.NavigationDisabledActionHandler - **DECLARES_METHOD** -> notification.actions_handlers.NavigationDisabledActionHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.NavigationDisabledActionHandler - **DECLARES_METHOD** -> notification.actions_handlers.NavigationDisabledActionHandler._NavigationDisabledActionHandler__showMessage (Runtime class dictionary)
- notification.actions_handlers.NavigationDisabledActionHandler - **DECLARES_PROPERTY** -> notification.actions_handlers.NavigationDisabledActionHandler.prbDispatcher (Runtime property descriptor)
- notification.actions_handlers.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.IBattleResultsService - **DECLARES_METHOD** -> notification.actions_handlers.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService - **DECLARES_METHOD** -> notification.actions_handlers.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService - **DECLARES_METHOD** -> notification.actions_handlers.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService - **DECLARES_METHOD** -> notification.actions_handlers.IBattleResultsService.getResultsVO (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService - **DECLARES_METHOD** -> notification.actions_handlers.IBattleResultsService.fini (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService - **DECLARES_METHOD** -> notification.actions_handlers.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService - **DECLARES_METHOD** -> notification.actions_handlers.IBattleResultsService.requestResults (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService - **DECLARES_METHOD** -> notification.actions_handlers.IBattleResultsService.requestEmblem (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService - **DECLARES_METHOD** -> notification.actions_handlers.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService - **DECLARES_METHOD** -> notification.actions_handlers.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService - **DECLARES_METHOD** -> notification.actions_handlers.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService - **DECLARES_METHOD** -> notification.actions_handlers.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService - **DECLARES_METHOD** -> notification.actions_handlers.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService - **DECLARES_METHOD** -> notification.actions_handlers.IBattleResultsService.clear (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService - **DECLARES_METHOD** -> notification.actions_handlers.IBattleResultsService.postResult (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService - **DECLARES_METHOD** -> notification.actions_handlers.IBattleResultsService.init (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService - **DECLARES_METHOD** -> notification.actions_handlers.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService - **DECLARES_METHOD** -> notification.actions_handlers.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService - **DECLARES_METHOD** -> notification.actions_handlers.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- notification.actions_handlers.IBattleResultsService - **DECLARES_METHOD** -> notification.actions_handlers.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- notification.actions_handlers.DeclinePrbInviteHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.DeclinePrbInviteHandler - **DECLARES_METHOD** -> notification.actions_handlers.DeclinePrbInviteHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.DeclinePrbInviteHandler - **DECLARES_METHOD** -> notification.actions_handlers.DeclinePrbInviteHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.DeclinePrbInviteHandler - **DECLARES_PROPERTY** -> notification.actions_handlers.DeclinePrbInviteHandler.prbInvites (Runtime property descriptor)
- notification.actions_handlers.DeclinePrbInviteHandler - **DECLARES_METHOD** -> notification.actions_handlers.DeclinePrbInviteHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.IWebController - **DECLARES_METHOD** -> notification.actions_handlers.IWebController.invalidate (Runtime class dictionary)
- notification.actions_handlers.IWebController - **DECLARES_METHOD** -> notification.actions_handlers.IWebController.addListener (Runtime class dictionary)
- notification.actions_handlers.IWebController - **DECLARES_METHOD** -> notification.actions_handlers.IWebController.getAccountProfile (Runtime class dictionary)
- notification.actions_handlers.IWebController - **DECLARES_METHOD** -> notification.actions_handlers.IWebController.requestUsers (Runtime class dictionary)
- notification.actions_handlers.IWebController - **DECLARES_METHOD** -> notification.actions_handlers.IWebController.getClanCommonData (Runtime class dictionary)
- notification.actions_handlers.IWebController - **DECLARES_METHOD** -> notification.actions_handlers.IWebController.stop (Runtime class dictionary)
- notification.actions_handlers.IWebController - **DECLARES_METHOD** -> notification.actions_handlers.IWebController.getClanDbID (Runtime class dictionary)
- notification.actions_handlers.IWebController - **DECLARES_METHOD** -> notification.actions_handlers.IWebController.isLoggedOn (Runtime class dictionary)
- notification.actions_handlers.IWebController - **DECLARES_METHOD** -> notification.actions_handlers.IWebController.fini (Runtime class dictionary)
- notification.actions_handlers.IWebController - **DECLARES_METHOD** -> notification.actions_handlers.IWebController.sendRequest (Runtime class dictionary)
- notification.actions_handlers.IWebController - **DECLARES_METHOD** -> notification.actions_handlers.IWebController.login (Runtime class dictionary)
- notification.actions_handlers.IWebController - **DECLARES_METHOD** -> notification.actions_handlers.IWebController.removeListener (Runtime class dictionary)
- notification.actions_handlers.IWebController - **DECLARES_METHOD** -> notification.actions_handlers.IWebController.getLimits (Runtime class dictionary)
- notification.actions_handlers.IWebController - **DECLARES_METHOD** -> notification.actions_handlers.IWebController.isAvailable (Runtime class dictionary)
- notification.actions_handlers.IWebController - **DECLARES_METHOD** -> notification.actions_handlers.IWebController.getClanDossier (Runtime class dictionary)
- notification.actions_handlers.IWebController - **DECLARES_METHOD** -> notification.actions_handlers.IWebController.resyncLogin (Runtime class dictionary)
- notification.actions_handlers.IWebController - **DECLARES_METHOD** -> notification.actions_handlers.IWebController.getWebRequester (Runtime class dictionary)
- notification.actions_handlers.IWebController - **DECLARES_PROPERTY** -> notification.actions_handlers.IWebController.isStarted (Runtime property descriptor)
- notification.actions_handlers.IWebController - **DECLARES_METHOD** -> notification.actions_handlers.IWebController.start (Runtime class dictionary)
- notification.actions_handlers.IWebController - **DECLARES_METHOD** -> notification.actions_handlers.IWebController.init (Runtime class dictionary)
- notification.actions_handlers.IWebController - **DECLARES_METHOD** -> notification.actions_handlers.IWebController.changeState (Runtime class dictionary)
- notification.actions_handlers.IWebController - **DECLARES_METHOD** -> notification.actions_handlers.IWebController.getStateID (Runtime class dictionary)
- notification.actions_handlers.IWebController - **DECLARES_METHOD** -> notification.actions_handlers.IWebController.onStateUpdated (Runtime class dictionary)
- notification.actions_handlers.IWebController - **DECLARES_METHOD** -> notification.actions_handlers.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- notification.actions_handlers.IWebController - **DECLARES_METHOD** -> notification.actions_handlers.IWebController.getAccessTokenData (Runtime class dictionary)
- notification.actions_handlers.IWebController - **DECLARES_METHOD** -> notification.actions_handlers.IWebController.isEnabled (Runtime class dictionary)
- notification.actions_handlers.IWebController - **DECLARES_METHOD** -> notification.actions_handlers.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- notification.actions_handlers._ClanAppHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers._ClanAppHandler - **DECLARES_METHOD** -> notification.actions_handlers._ClanAppHandler._getAccountID (Runtime class dictionary)
- notification.actions_handlers._ClanAppHandler - **DECLARES_METHOD** -> notification.actions_handlers._ClanAppHandler._getApplicationID (Runtime class dictionary)
- notification.actions_handlers._OpenCollectionRenewHandler - **INHERITS** -> notification.actions_handlers._OpenCollectionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenCollectionRenewHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenCollectionRenewHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenCollectionRenewHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenCollectionRenewHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.VehicleSelectionNotificationLogger - **INHERITS** -> uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger (Runtime class __bases__)
- notification.actions_handlers.VehicleSelectionNotificationLogger - **DECLARES_METHOD** -> notification.actions_handlers.VehicleSelectionNotificationLogger.handleDisplayedAction (Runtime class dictionary)
- notification.actions_handlers.VehicleSelectionNotificationLogger - **DECLARES_METHOD** -> notification.actions_handlers.VehicleSelectionNotificationLogger.handleClickAction (Runtime class dictionary)
- notification.actions_handlers.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- notification.actions_handlers.NOTIFICATION_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.actions_handlers._OpenPersonalReservesHandler - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenPersonalReservesHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenPersonalReservesHandler.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenPersonalReservesHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenPersonalReservesHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenPersonalReservesHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenPersonalReservesHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers - **IMPORTS** -> gui.ranked_battles.ranked_helpers (Runtime module namespace reference)
- notification.actions_handlers.OpenPollHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.OpenPollHandler - **DECLARES_METHOD** -> notification.actions_handlers.OpenPollHandler._OpenPollHandler__doOpen (Runtime class dictionary)
- notification.actions_handlers.OpenPollHandler - **DECLARES_METHOD** -> notification.actions_handlers.OpenPollHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.OpenPollHandler - **DECLARES_METHOD** -> notification.actions_handlers.OpenPollHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.OpenPollHandler - **DECLARES_METHOD** -> notification.actions_handlers.OpenPollHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers - **EXPOSES_RUNTIME_INSTANCE** -> predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- notification.actions_handlers._AcceptClanInviteHandler - **INHERITS** -> notification.actions_handlers._ClanInviteHandler (Runtime class __bases__)
- notification.actions_handlers._AcceptClanInviteHandler - **DECLARES_METHOD** -> notification.actions_handlers._AcceptClanInviteHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._AcceptClanInviteHandler - **DECLARES_METHOD** -> notification.actions_handlers._AcceptClanInviteHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers._AcceptClanInviteHandler - **DECLARES_METHOD** -> notification.actions_handlers._AcceptClanInviteHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenIntegratedAuctionStart - **INHERITS** -> notification.actions_handlers._OpenIntegratedAuction (Runtime class __bases__)
- notification.actions_handlers._OpenIntegratedAuctionStart - **DECLARES_METHOD** -> notification.actions_handlers._OpenIntegratedAuctionStart.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenIntegratedAuctionStart - **DECLARES_METHOD** -> notification.actions_handlers._OpenIntegratedAuctionStart.getActions (Runtime class dictionary)
- notification.actions_handlers._ShowArenaResultHandler - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._ShowArenaResultHandler - **DECLARES_METHOD** -> notification.actions_handlers._ShowArenaResultHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._ShowArenaResultHandler - **DECLARES_METHOD** -> notification.actions_handlers._ShowArenaResultHandler._showWindow (Runtime class dictionary)
- notification.actions_handlers._ShowArenaResultHandler - **DECLARES_METHOD** -> notification.actions_handlers._ShowArenaResultHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers._ShowArenaResultHandler - **DECLARES_METHOD** -> notification.actions_handlers._ShowArenaResultHandler._updateNotification (Runtime class dictionary)
- notification.actions_handlers._ShowArenaResultHandler - **DECLARES_METHOD** -> notification.actions_handlers._ShowArenaResultHandler._showI18nMessage (Runtime class dictionary)
- notification.actions_handlers._OpenLootBoxesHandler - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenLootBoxesHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenLootBoxesHandler.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenLootBoxesHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenLootBoxesHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenLootBoxesHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenLootBoxesHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenGoldExchangeWindow - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenGoldExchangeWindow - **DECLARES_METHOD** -> notification.actions_handlers._OpenGoldExchangeWindow.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenGoldExchangeWindow - **DECLARES_METHOD** -> notification.actions_handlers._OpenGoldExchangeWindow.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenGoldExchangeWindow - **DECLARES_METHOD** -> notification.actions_handlers._OpenGoldExchangeWindow.getNotType (Runtime class dictionary)
- notification.actions_handlers.OpenCustomizationHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.OpenCustomizationHandler - **DECLARES_METHOD** -> notification.actions_handlers.OpenCustomizationHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.OpenCustomizationHandler - **DECLARES_METHOD** -> notification.actions_handlers.OpenCustomizationHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.OpenCustomizationHandler - **DECLARES_METHOD** -> notification.actions_handlers.OpenCustomizationHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.NOTIFICATION_BUTTON_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.actions_handlers._OpenBattlePassChapterChoiceView - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenBattlePassChapterChoiceView - **DECLARES_METHOD** -> notification.actions_handlers._OpenBattlePassChapterChoiceView.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenBattlePassChapterChoiceView - **DECLARES_METHOD** -> notification.actions_handlers._OpenBattlePassChapterChoiceView.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenBattlePassChapterChoiceView - **DECLARES_METHOD** -> notification.actions_handlers._OpenBattlePassChapterChoiceView.getNotType (Runtime class dictionary)
- notification.actions_handlers.SelectBattleRoyaleMode - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.SelectBattleRoyaleMode - **DECLARES_METHOD** -> notification.actions_handlers.SelectBattleRoyaleMode.getActions (Runtime class dictionary)
- notification.actions_handlers.SelectBattleRoyaleMode - **DECLARES_METHOD** -> notification.actions_handlers.SelectBattleRoyaleMode.handleAction (Runtime class dictionary)
- notification.actions_handlers.SelectBattleRoyaleMode - **DECLARES_METHOD** -> notification.actions_handlers.SelectBattleRoyaleMode.getNotType (Runtime class dictionary)
- notification.actions_handlers.AdvancedAchievementButtons - **INHERITS** -> enum.Enum (Runtime class __bases__)
- notification.actions_handlers.AdvancedAchievementButtons - **DECLARES_METHOD** -> notification.actions_handlers.AdvancedAchievementButtons._member_type_ (Runtime class dictionary)
- notification.actions_handlers.IWinbackController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.actions_handlers.IWinbackController - **DECLARES_METHOD** -> notification.actions_handlers.IWinbackController.parseOfferToken (Runtime class dictionary)
- notification.actions_handlers.IWinbackController - **DECLARES_METHOD** -> notification.actions_handlers.IWinbackController.isFinished (Runtime class dictionary)
- notification.actions_handlers.IWinbackController - **DECLARES_PROPERTY** -> notification.actions_handlers.IWinbackController.winbackPromoURL (Runtime property descriptor)
- notification.actions_handlers.IWinbackController - **DECLARES_METHOD** -> notification.actions_handlers.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- notification.actions_handlers.IWinbackController - **DECLARES_METHOD** -> notification.actions_handlers.IWinbackController.getQuestType (Runtime class dictionary)
- notification.actions_handlers.IWinbackController - **DECLARES_METHOD** -> notification.actions_handlers.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- notification.actions_handlers.IWinbackController - **DECLARES_METHOD** -> notification.actions_handlers.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- notification.actions_handlers.IWinbackController - **DECLARES_METHOD** -> notification.actions_handlers.IWinbackController.getQuestIdx (Runtime class dictionary)
- notification.actions_handlers.IWinbackController - **DECLARES_PROPERTY** -> notification.actions_handlers.IWinbackController.winbackConfig (Runtime property descriptor)
- notification.actions_handlers.IWinbackController - **DECLARES_METHOD** -> notification.actions_handlers.IWinbackController.isEnabled (Runtime class dictionary)
- notification.actions_handlers.IWinbackController - **DECLARES_PROPERTY** -> notification.actions_handlers.IWinbackController.winbackQuests (Runtime property descriptor)
- notification.actions_handlers.IWinbackController - **DECLARES_METHOD** -> notification.actions_handlers.IWinbackController.isWinbackQuest (Runtime class dictionary)
- notification.actions_handlers.IWinbackController - **DECLARES_METHOD** -> notification.actions_handlers.IWinbackController.isPromoEnabled (Runtime class dictionary)
- notification.actions_handlers.IWinbackController - **DECLARES_METHOD** -> notification.actions_handlers.IWinbackController.isModeAvailable (Runtime class dictionary)
- notification.actions_handlers.IWinbackController - **DECLARES_METHOD** -> notification.actions_handlers.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- notification.actions_handlers.SecurityLinkHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.SecurityLinkHandler - **DECLARES_METHOD** -> notification.actions_handlers.SecurityLinkHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.SecurityLinkHandler - **DECLARES_METHOD** -> notification.actions_handlers.SecurityLinkHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.SecurityLinkHandler - **DECLARES_METHOD** -> notification.actions_handlers.SecurityLinkHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpentBlueprintsConvertSale - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpentBlueprintsConvertSale - **DECLARES_METHOD** -> notification.actions_handlers._OpentBlueprintsConvertSale.doAction (Runtime class dictionary)
- notification.actions_handlers._OpentBlueprintsConvertSale - **DECLARES_METHOD** -> notification.actions_handlers._OpentBlueprintsConvertSale.getActions (Runtime class dictionary)
- notification.actions_handlers._OpentBlueprintsConvertSale - **DECLARES_METHOD** -> notification.actions_handlers._OpentBlueprintsConvertSale.getNotType (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.actions_handlers.ICollectionsSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ICollectionsSystemController.getCollectionIDs (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ICollectionsSystemController.getNewCollectionItemCount (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ICollectionsSystemController.getCollectionItem (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ICollectionsSystemController.isItemReceived (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ICollectionsSystemController.getCollection (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ICollectionsSystemController.getLinkedCollections (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ICollectionsSystemController.getMaxProgressItemCount (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ICollectionsSystemController.getCollectionByName (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ICollectionsSystemController.getNewLinkedCollectionsItemCount (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ICollectionsSystemController.isRelatedEventActive (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ICollectionsSystemController.isEnabled (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController - **DECLARES_PROPERTY** -> notification.actions_handlers.ICollectionsSystemController.cache (Runtime property descriptor)
- notification.actions_handlers.ICollectionsSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ICollectionsSystemController.isRewardReceived (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ICollectionsSystemController.isCollectionCompleted (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ICollectionsSystemController.getMaxItemCount (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ICollectionsSystemController.getReceivedItemCount (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ICollectionsSystemController.getCollections (Runtime class dictionary)
- notification.actions_handlers.ICollectionsSystemController - **DECLARES_METHOD** -> notification.actions_handlers.ICollectionsSystemController.getReceivedProgressItemCount (Runtime class dictionary)
- notification.actions_handlers._OpenAchievementsScreen - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenAchievementsScreen - **DECLARES_METHOD** -> notification.actions_handlers._OpenAchievementsScreen.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenAchievementsScreen - **DECLARES_METHOD** -> notification.actions_handlers._OpenAchievementsScreen.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenAchievementsScreen - **DECLARES_METHOD** -> notification.actions_handlers._OpenAchievementsScreen.getNotType (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.IHangarSpace - **DECLARES_METHOD** -> notification.actions_handlers.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace - **DECLARES_METHOD** -> notification.actions_handlers.IHangarSpace.getAnchorParams (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace - **DECLARES_METHOD** -> notification.actions_handlers.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace - **DECLARES_METHOD** -> notification.actions_handlers.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace - **DECLARES_PROPERTY** -> notification.actions_handlers.IHangarSpace.isModelLoaded (Runtime property descriptor)
- notification.actions_handlers.IHangarSpace - **DECLARES_METHOD** -> notification.actions_handlers.IHangarSpace.removeVehicle (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace - **DECLARES_PROPERTY** -> notification.actions_handlers.IHangarSpace.visibilityMask (Runtime property descriptor)
- notification.actions_handlers.IHangarSpace - **DECLARES_METHOD** -> notification.actions_handlers.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace - **DECLARES_METHOD** -> notification.actions_handlers.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace - **DECLARES_PROPERTY** -> notification.actions_handlers.IHangarSpace.space (Runtime property descriptor)
- notification.actions_handlers.IHangarSpace - **DECLARES_METHOD** -> notification.actions_handlers.IHangarSpace.init (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace - **DECLARES_METHOD** -> notification.actions_handlers.IHangarSpace.refreshSpace (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace - **DECLARES_METHOD** -> notification.actions_handlers.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace - **DECLARES_METHOD** -> notification.actions_handlers.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace - **DECLARES_METHOD** -> notification.actions_handlers.IHangarSpace.destroy (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace - **DECLARES_METHOD** -> notification.actions_handlers.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace - **DECLARES_PROPERTY** -> notification.actions_handlers.IHangarSpace.isPremium (Runtime property descriptor)
- notification.actions_handlers.IHangarSpace - **DECLARES_PROPERTY** -> notification.actions_handlers.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- notification.actions_handlers.IHangarSpace - **DECLARES_PROPERTY** -> notification.actions_handlers.IHangarSpace.spaceInited (Runtime property descriptor)
- notification.actions_handlers.IHangarSpace - **DECLARES_PROPERTY** -> notification.actions_handlers.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- notification.actions_handlers.IHangarSpace - **DECLARES_METHOD** -> notification.actions_handlers.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace - **DECLARES_PROPERTY** -> notification.actions_handlers.IHangarSpace.spaceID (Runtime property descriptor)
- notification.actions_handlers.IHangarSpace - **DECLARES_PROPERTY** -> notification.actions_handlers.IHangarSpace.spacePath (Runtime property descriptor)
- notification.actions_handlers.IHangarSpace - **DECLARES_METHOD** -> notification.actions_handlers.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace - **DECLARES_METHOD** -> notification.actions_handlers.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace - **DECLARES_METHOD** -> notification.actions_handlers.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace - **DECLARES_METHOD** -> notification.actions_handlers.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace - **DECLARES_METHOD** -> notification.actions_handlers.IHangarSpace.spaceLoading (Runtime class dictionary)
- notification.actions_handlers.IHangarSpace - **DECLARES_PROPERTY** -> notification.actions_handlers.IHangarSpace.inited (Runtime property descriptor)
- notification.actions_handlers.IHangarSpace - **DECLARES_PROPERTY** -> notification.actions_handlers.IHangarSpace.videoCameraController (Runtime property descriptor)
- notification.actions_handlers.IHangarSpace - **DECLARES_METHOD** -> notification.actions_handlers.IHangarSpace.updateVehicle (Runtime class dictionary)
- notification.actions_handlers.AdvancedAchievementViewKey - **INHERITS** -> enum.Enum (Runtime class __bases__)
- notification.actions_handlers.AdvancedAchievementViewKey - **DECLARES_METHOD** -> notification.actions_handlers.AdvancedAchievementViewKey._member_type_ (Runtime class dictionary)
- notification.actions_handlers.HangarSoundWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.HangarSoundWebApi - **DECLARES_METHOD** -> notification.actions_handlers.HangarSoundWebApi.getHandlers (Runtime class dictionary)
- notification.actions_handlers.HangarSoundWebApi - **DECLARES_METHOD** -> notification.actions_handlers.HangarSoundWebApi._hangarSoundFini (Runtime class dictionary)
- notification.actions_handlers.HangarSoundWebApi - **DECLARES_METHOD** -> notification.actions_handlers.HangarSoundWebApi.hangarSound (Runtime class dictionary)
- notification.actions_handlers.RequestResultsContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.RequestResultsContext - **DECLARES_METHOD** -> notification.actions_handlers.RequestResultsContext.needToShowImmediately (Runtime class dictionary)
- notification.actions_handlers.RequestResultsContext - **DECLARES_METHOD** -> notification.actions_handlers.RequestResultsContext.resetCache (Runtime class dictionary)
- notification.actions_handlers.RequestResultsContext - **DECLARES_METHOD** -> notification.actions_handlers.RequestResultsContext.getArenaUniqueID (Runtime class dictionary)
- notification.actions_handlers.RequestResultsContext - **DECLARES_METHOD** -> notification.actions_handlers.RequestResultsContext.getArenaBonusType (Runtime class dictionary)
- notification.actions_handlers.RequestResultsContext - **DECLARES_METHOD** -> notification.actions_handlers.RequestResultsContext.needToShowIfPosted (Runtime class dictionary)
- notification.actions_handlers - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- notification.actions_handlers._ShowClanProfileHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers._ShowClanProfileHandler - **DECLARES_METHOD** -> notification.actions_handlers._ShowClanProfileHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._ShowClanProfileHandler - **DECLARES_METHOD** -> notification.actions_handlers._ShowClanProfileHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers._ShowClanProfileHandler - **DECLARES_METHOD** -> notification.actions_handlers._ShowClanProfileHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.CustomizationTabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.actions_handlers - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- notification.actions_handlers.ShowRankedFinalYearHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.ShowRankedFinalYearHandler - **DECLARES_METHOD** -> notification.actions_handlers.ShowRankedFinalYearHandler._ShowRankedFinalYearHandler__showFinalAward (Runtime class dictionary)
- notification.actions_handlers.ShowRankedFinalYearHandler - **DECLARES_METHOD** -> notification.actions_handlers.ShowRankedFinalYearHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.ShowRankedFinalYearHandler - **DECLARES_METHOD** -> notification.actions_handlers.ShowRankedFinalYearHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.ShowRankedFinalYearHandler - **DECLARES_METHOD** -> notification.actions_handlers.ShowRankedFinalYearHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- notification.actions_handlers.defaultdict - **DECLARES_METHOD** -> notification.actions_handlers.defaultdict.copy (Runtime class dictionary)
- notification.actions_handlers._LootBoxSystemAutoOpenHandler - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._LootBoxSystemAutoOpenHandler - **DECLARES_METHOD** -> notification.actions_handlers._LootBoxSystemAutoOpenHandler.doAction (Runtime class dictionary)
- notification.actions_handlers._LootBoxSystemAutoOpenHandler - **DECLARES_METHOD** -> notification.actions_handlers._LootBoxSystemAutoOpenHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._LootBoxSystemAutoOpenHandler - **DECLARES_METHOD** -> notification.actions_handlers._LootBoxSystemAutoOpenHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenPrestigeVehicleStats - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenPrestigeVehicleStats - **DECLARES_METHOD** -> notification.actions_handlers._OpenPrestigeVehicleStats.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenPrestigeVehicleStats - **DECLARES_METHOD** -> notification.actions_handlers._OpenPrestigeVehicleStats.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenPrestigeVehicleStats - **DECLARES_METHOD** -> notification.actions_handlers._OpenPrestigeVehicleStats.getNotType (Runtime class dictionary)
- notification.actions_handlers._ShowClanInvitesHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers._ShowClanInvitesHandler - **DECLARES_METHOD** -> notification.actions_handlers._ShowClanInvitesHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._ShowClanInvitesHandler - **DECLARES_METHOD** -> notification.actions_handlers._ShowClanInvitesHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers._ShowClanInvitesHandler - **DECLARES_METHOD** -> notification.actions_handlers._ShowClanInvitesHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers - **IMPORTS** -> typing (Runtime module namespace reference)
- notification.actions_handlers._ShowClanAppUserInfoHandler - **INHERITS** -> notification.actions_handlers._ClanAppHandler (Runtime class __bases__)
- notification.actions_handlers._ShowClanAppUserInfoHandler - **DECLARES_METHOD** -> notification.actions_handlers._ShowClanAppUserInfoHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._ShowClanAppUserInfoHandler - **DECLARES_METHOD** -> notification.actions_handlers._ShowClanAppUserInfoHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers._ShowClanAppUserInfoHandler - **DECLARES_METHOD** -> notification.actions_handlers._ShowClanAppUserInfoHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._ShowClanAppsHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers._ShowClanAppsHandler - **DECLARES_METHOD** -> notification.actions_handlers._ShowClanAppsHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._ShowClanAppsHandler - **DECLARES_METHOD** -> notification.actions_handlers._ShowClanAppsHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers._ShowClanAppsHandler - **DECLARES_METHOD** -> notification.actions_handlers._ShowClanAppsHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenMapboxProgression - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenMapboxProgression - **DECLARES_METHOD** -> notification.actions_handlers._OpenMapboxProgression.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenMapboxProgression - **DECLARES_METHOD** -> notification.actions_handlers._OpenMapboxProgression.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenMapboxProgression - **DECLARES_METHOD** -> notification.actions_handlers._OpenMapboxProgression.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenPunishmentWindowHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenPunishmentWindowHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenPunishmentWindowHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenPunishmentWindowHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenPunishmentWindowHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers._OpenPunishmentWindowHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenPunishmentWindowHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._WotPlusExpiredNotification - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._WotPlusExpiredNotification - **DECLARES_METHOD** -> notification.actions_handlers._WotPlusExpiredNotification.doAction (Runtime class dictionary)
- notification.actions_handlers._WotPlusExpiredNotification - **DECLARES_METHOD** -> notification.actions_handlers._WotPlusExpiredNotification.getActions (Runtime class dictionary)
- notification.actions_handlers._WotPlusExpiredNotification - **DECLARES_METHOD** -> notification.actions_handlers._WotPlusExpiredNotification.getNotType (Runtime class dictionary)
- notification.actions_handlers.AdvancedAchievementLogger - **INHERITS** -> uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger (Runtime class __bases__)
- notification.actions_handlers.AdvancedAchievementLogger - **DECLARES_METHOD** -> notification.actions_handlers.AdvancedAchievementLogger._AdvancedAchievementLogger__getStateInfo (Runtime class dictionary)
- notification.actions_handlers.AdvancedAchievementLogger - **DECLARES_METHOD** -> notification.actions_handlers.AdvancedAchievementLogger.logCardClick (Runtime class dictionary)
- notification.actions_handlers.AdvancedAchievementLogger - **DECLARES_METHOD** -> notification.actions_handlers.AdvancedAchievementLogger.logCategoryClick (Runtime class dictionary)
- notification.actions_handlers.AdvancedAchievementLogger - **DECLARES_METHOD** -> notification.actions_handlers.AdvancedAchievementLogger.onViewOpen (Runtime class dictionary)
- notification.actions_handlers.AdvancedAchievementLogger - **DECLARES_METHOD** -> notification.actions_handlers.AdvancedAchievementLogger.logClick (Runtime class dictionary)
- notification.actions_handlers.ShowRankedSeasonCompleteHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.ShowRankedSeasonCompleteHandler - **DECLARES_METHOD** -> notification.actions_handlers.ShowRankedSeasonCompleteHandler._ShowRankedSeasonCompleteHandler__showSeasonAward (Runtime class dictionary)
- notification.actions_handlers.ShowRankedSeasonCompleteHandler - **DECLARES_METHOD** -> notification.actions_handlers.ShowRankedSeasonCompleteHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.ShowRankedSeasonCompleteHandler - **DECLARES_METHOD** -> notification.actions_handlers.ShowRankedSeasonCompleteHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.ShowRankedSeasonCompleteHandler - **DECLARES_METHOD** -> notification.actions_handlers.ShowRankedSeasonCompleteHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.ShowRankedYearPositionHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.ShowRankedYearPositionHandler - **DECLARES_METHOD** -> notification.actions_handlers.ShowRankedYearPositionHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.ShowRankedYearPositionHandler - **DECLARES_METHOD** -> notification.actions_handlers.ShowRankedYearPositionHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.ShowRankedYearPositionHandler - **DECLARES_METHOD** -> notification.actions_handlers.ShowRankedYearPositionHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.prbInvitesProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- notification.actions_handlers._AffirmativePM3Notification - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._AffirmativePM3Notification - **DECLARES_METHOD** -> notification.actions_handlers._AffirmativePM3Notification.doAction (Runtime class dictionary)
- notification.actions_handlers._AffirmativePM3Notification - **DECLARES_METHOD** -> notification.actions_handlers._AffirmativePM3Notification.getActions (Runtime class dictionary)
- notification.actions_handlers._AffirmativePM3Notification - **DECLARES_METHOD** -> notification.actions_handlers._AffirmativePM3Notification.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenCollectionHandler - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenCollectionHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenCollectionHandler.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenCollectionHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenCollectionHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenCollectionHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenCollectionHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenWinbackSelectableRewardView - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenWinbackSelectableRewardView - **DECLARES_METHOD** -> notification.actions_handlers._OpenWinbackSelectableRewardView.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenWinbackSelectableRewardView - **DECLARES_METHOD** -> notification.actions_handlers._OpenWinbackSelectableRewardView.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenWinbackSelectableRewardView - **DECLARES_METHOD** -> notification.actions_handlers._OpenWinbackSelectableRewardView.getNotType (Runtime class dictionary)
- notification.actions_handlers.IMapboxController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.actions_handlers.IMapboxController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- notification.actions_handlers.IMapboxController - **DECLARES_METHOD** -> notification.actions_handlers.IMapboxController.isMapboxMode (Runtime class dictionary)
- notification.actions_handlers.IMapboxController - **DECLARES_METHOD** -> notification.actions_handlers.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- notification.actions_handlers.IMapboxController - **DECLARES_METHOD** -> notification.actions_handlers.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- notification.actions_handlers.IMapboxController - **DECLARES_METHOD** -> notification.actions_handlers.IMapboxController.addProgressionListener (Runtime class dictionary)
- notification.actions_handlers.IMapboxController - **DECLARES_METHOD** -> notification.actions_handlers.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- notification.actions_handlers.IMapboxController - **DECLARES_METHOD** -> notification.actions_handlers.IMapboxController.addVisitedMap (Runtime class dictionary)
- notification.actions_handlers.IMapboxController - **DECLARES_METHOD** -> notification.actions_handlers.IMapboxController.getProgressionData (Runtime class dictionary)
- notification.actions_handlers.IMapboxController - **DECLARES_METHOD** -> notification.actions_handlers.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- notification.actions_handlers.IMapboxController - **DECLARES_METHOD** -> notification.actions_handlers.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- notification.actions_handlers.IMapboxController - **DECLARES_METHOD** -> notification.actions_handlers.IMapboxController.getAlertBlock (Runtime class dictionary)
- notification.actions_handlers.IMapboxController - **DECLARES_METHOD** -> notification.actions_handlers.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- notification.actions_handlers.IMapboxController - **DECLARES_METHOD** -> notification.actions_handlers.IMapboxController.isEnabled (Runtime class dictionary)
- notification.actions_handlers.IMapboxController - **DECLARES_METHOD** -> notification.actions_handlers.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- notification.actions_handlers.IMapboxController - **DECLARES_METHOD** -> notification.actions_handlers.IMapboxController.isMapVisited (Runtime class dictionary)
- notification.actions_handlers.IMapboxController - **DECLARES_METHOD** -> notification.actions_handlers.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- notification.actions_handlers.IMapboxController - **DECLARES_METHOD** -> notification.actions_handlers.IMapboxController.isActive (Runtime class dictionary)
- notification.actions_handlers.IMapboxController - **DECLARES_METHOD** -> notification.actions_handlers.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- notification.actions_handlers.IMapboxController - **DECLARES_METHOD** -> notification.actions_handlers.IMapboxController.getModeSettings (Runtime class dictionary)
- notification.actions_handlers.IMapboxController - **DECLARES_METHOD** -> notification.actions_handlers.IMapboxController.showSurvey (Runtime class dictionary)
- notification.actions_handlers.IMapboxController - **DECLARES_METHOD** -> notification.actions_handlers.IMapboxController.removeProgressionListener (Runtime class dictionary)
- notification.actions_handlers.IMapboxController - **DECLARES_PROPERTY** -> notification.actions_handlers.IMapboxController.surveyManager (Runtime property descriptor)
- notification.actions_handlers.prbDispatcherProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- notification.actions_handlers._OpenSeniorityAwardsVehicleSelection - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenSeniorityAwardsVehicleSelection - **DECLARES_METHOD** -> notification.actions_handlers._OpenSeniorityAwardsVehicleSelection.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenSeniorityAwardsVehicleSelection - **DECLARES_METHOD** -> notification.actions_handlers._OpenSeniorityAwardsVehicleSelection.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenSeniorityAwardsVehicleSelection - **DECLARES_METHOD** -> notification.actions_handlers._OpenSeniorityAwardsVehicleSelection.getNotType (Runtime class dictionary)
- notification.actions_handlers.NotificationsActionsHandlers - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.NotificationsActionsHandlers - **DECLARES_METHOD** -> notification.actions_handlers.NotificationsActionsHandlers.cleanUp (Runtime class dictionary)
- notification.actions_handlers.NotificationsActionsHandlers - **DECLARES_METHOD** -> notification.actions_handlers.NotificationsActionsHandlers.handleAction (Runtime class dictionary)
- notification.actions_handlers - **IMPORTS** -> gui.shared.actions (Runtime module namespace reference)
- notification.actions_handlers._OpenMissingEventsHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenMissingEventsHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenMissingEventsHandler._OpenMissingEventsHandler__showErrorMessage (Runtime class dictionary)
- notification.actions_handlers._OpenMissingEventsHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenMissingEventsHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenMissingEventsHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenMissingEventsHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers._OpenMissingEventsHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenMissingEventsHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.ShowBattleResultsHandler - **INHERITS** -> notification.actions_handlers._ShowArenaResultHandler (Runtime class __bases__)
- notification.actions_handlers.ShowBattleResultsHandler - **DECLARES_METHOD** -> notification.actions_handlers.ShowBattleResultsHandler._showWindow (Runtime class dictionary)
- notification.actions_handlers.ShowBattleResultsHandler - **DECLARES_METHOD** -> notification.actions_handlers.ShowBattleResultsHandler._canNavigate (Runtime class dictionary)
- notification.actions_handlers.ShowBattleResultsHandler - **DECLARES_METHOD** -> notification.actions_handlers.ShowBattleResultsHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.ShowBattleResultsHandler - **DECLARES_METHOD** -> notification.actions_handlers.ShowBattleResultsHandler._updateNotification (Runtime class dictionary)
- notification.actions_handlers._OpenCrewPostProgression - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenCrewPostProgression - **DECLARES_METHOD** -> notification.actions_handlers._OpenCrewPostProgression.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenCrewPostProgression - **DECLARES_METHOD** -> notification.actions_handlers._OpenCrewPostProgression.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenCrewPostProgression - **DECLARES_METHOD** -> notification.actions_handlers._OpenCrewPostProgression.getNotType (Runtime class dictionary)
- notification.actions_handlers._ClaimRewardPostProgression - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._ClaimRewardPostProgression - **DECLARES_METHOD** -> notification.actions_handlers._ClaimRewardPostProgression.doAction (Runtime class dictionary)
- notification.actions_handlers._ClaimRewardPostProgression - **DECLARES_METHOD** -> notification.actions_handlers._ClaimRewardPostProgression.getActions (Runtime class dictionary)
- notification.actions_handlers._ClaimRewardPostProgression - **DECLARES_METHOD** -> notification.actions_handlers._ClaimRewardPostProgression.getNotType (Runtime class dictionary)
- notification.actions_handlers.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.long - **DECLARES_METHOD** -> notification.actions_handlers.long.conjugate (Runtime class dictionary)
- notification.actions_handlers.long - **DECLARES_METHOD** -> notification.actions_handlers.long.bit_length (Runtime class dictionary)
- notification.actions_handlers.PENALTY_TYPES - **INHERITS** -> enum.Enum (Runtime class __bases__)
- notification.actions_handlers.PENALTY_TYPES - **DECLARES_METHOD** -> notification.actions_handlers.PENALTY_TYPES._member_type_ (Runtime class dictionary)
- notification.actions_handlers._OpenIntegratedAuctionFinish - **INHERITS** -> notification.actions_handlers._OpenIntegratedAuction (Runtime class __bases__)
- notification.actions_handlers._OpenIntegratedAuctionFinish - **DECLARES_METHOD** -> notification.actions_handlers._OpenIntegratedAuctionFinish.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenIntegratedAuctionFinish - **DECLARES_METHOD** -> notification.actions_handlers._OpenIntegratedAuctionFinish.getActions (Runtime class dictionary)
- notification.actions_handlers.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.NotificationPriorityLevel - **DECLARES_METHOD** -> notification.actions_handlers.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- notification.actions_handlers.StatusTypes - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- notification.actions_handlers.StatusTypes - **DECLARES_METHOD** -> notification.actions_handlers.StatusTypes._member_type_ (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.buyItems (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.setDOFenabled (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.fini (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.createCtx (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.destroyCtx (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.getCamouflages (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.resetHighlighting (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.closeCustomization (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.getStyles (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.init (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.showCustomization (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.getPaints (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.selectRegions (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.getItems (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.stopHighlighter (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_PROPERTY** -> notification.actions_handlers.ICustomizationService.isOver3dScene (Runtime property descriptor)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.getHightlighter (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.getAnchorParams (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.startHighlighter (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.getSelectionMode (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.setDOFparams (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_PROPERTY** -> notification.actions_handlers.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.getItemByID (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.isRegionSelected (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.getCtx (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.highlightRegions (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.getItemByCD (Runtime class dictionary)
- notification.actions_handlers.ICustomizationService - **DECLARES_METHOD** -> notification.actions_handlers.ICustomizationService.sellItem (Runtime class dictionary)
- notification.actions_handlers._OpenIntegratedAuction - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenIntegratedAuction - **DECLARES_METHOD** -> notification.actions_handlers._OpenIntegratedAuction.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenIntegratedAuction - **DECLARES_METHOD** -> notification.actions_handlers._OpenIntegratedAuction.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenIntegratedAuction - **DECLARES_METHOD** -> notification.actions_handlers._OpenIntegratedAuction.getNotType (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.actions_handlers.IBattleRoyaleController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.fightClick (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.getQuests (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_PROPERTY** -> notification.actions_handlers.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.getModeState (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.isActive (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- notification.actions_handlers.IBattleRoyaleController - **DECLARES_METHOD** -> notification.actions_handlers.IBattleRoyaleController.getStats (Runtime class dictionary)
- notification.actions_handlers._ChallengesReminderNotification - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._ChallengesReminderNotification - **DECLARES_METHOD** -> notification.actions_handlers._ChallengesReminderNotification.doAction (Runtime class dictionary)
- notification.actions_handlers._ChallengesReminderNotification - **DECLARES_METHOD** -> notification.actions_handlers._ChallengesReminderNotification.getActions (Runtime class dictionary)
- notification.actions_handlers._ChallengesReminderNotification - **DECLARES_METHOD** -> notification.actions_handlers._ChallengesReminderNotification.getNotType (Runtime class dictionary)
- notification.actions_handlers - **IMPORTS** -> gui.wgcg.clan.contexts (Runtime module namespace reference)
- notification.actions_handlers._OpenPM3Operation - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenPM3Operation - **DECLARES_METHOD** -> notification.actions_handlers._OpenPM3Operation.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenPM3Operation - **DECLARES_METHOD** -> notification.actions_handlers._OpenPM3Operation.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenPM3Operation - **DECLARES_METHOD** -> notification.actions_handlers._OpenPM3Operation.getNotType (Runtime class dictionary)
- notification.actions_handlers.CustomizationModes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.actions_handlers._OpenEpicBattlesAfterBattleWindow - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenEpicBattlesAfterBattleWindow - **DECLARES_METHOD** -> notification.actions_handlers._OpenEpicBattlesAfterBattleWindow.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenEpicBattlesAfterBattleWindow - **DECLARES_METHOD** -> notification.actions_handlers._OpenEpicBattlesAfterBattleWindow.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenEpicBattlesAfterBattleWindow - **DECLARES_METHOD** -> notification.actions_handlers._OpenEpicBattlesAfterBattleWindow.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenProgressiveRewardView - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenProgressiveRewardView - **DECLARES_METHOD** -> notification.actions_handlers._OpenProgressiveRewardView.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenProgressiveRewardView - **DECLARES_METHOD** -> notification.actions_handlers._OpenProgressiveRewardView.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenProgressiveRewardView - **DECLARES_METHOD** -> notification.actions_handlers._OpenProgressiveRewardView.getNotType (Runtime class dictionary)
- notification.actions_handlers.ProlongStyleRent - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.ProlongStyleRent - **DECLARES_METHOD** -> notification.actions_handlers.ProlongStyleRent.getActions (Runtime class dictionary)
- notification.actions_handlers.ProlongStyleRent - **DECLARES_METHOD** -> notification.actions_handlers.ProlongStyleRent.handleAction (Runtime class dictionary)
- notification.actions_handlers.ProlongStyleRent - **DECLARES_METHOD** -> notification.actions_handlers.ProlongStyleRent.getNotType (Runtime class dictionary)
- notification.actions_handlers.IBrowserController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.actions_handlers.IBrowserController - **DECLARES_METHOD** -> notification.actions_handlers.IBrowserController.load (Runtime class dictionary)
- notification.actions_handlers.IBrowserController - **DECLARES_METHOD** -> notification.actions_handlers.IBrowserController.getAllBrowsers (Runtime class dictionary)
- notification.actions_handlers.IBrowserController - **DECLARES_METHOD** -> notification.actions_handlers.IBrowserController.removeFilterHandler (Runtime class dictionary)
- notification.actions_handlers.IBrowserController - **DECLARES_METHOD** -> notification.actions_handlers.IBrowserController.addFilterHandler (Runtime class dictionary)
- notification.actions_handlers.IBrowserController - **DECLARES_METHOD** -> notification.actions_handlers.IBrowserController.getBrowser (Runtime class dictionary)
- notification.actions_handlers.IBrowserController - **DECLARES_METHOD** -> notification.actions_handlers.IBrowserController.delBrowser (Runtime class dictionary)
- notification.actions_handlers.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- notification.actions_handlers.IChallengesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.actions_handlers.IChallengesController - **DECLARES_METHOD** -> notification.actions_handlers.IChallengesController.isEnoughMoneyForRestart (Runtime class dictionary)
- notification.actions_handlers.IChallengesController - **DECLARES_METHOD** -> notification.actions_handlers.IChallengesController.getSoonEndingChallenges (Runtime class dictionary)
- notification.actions_handlers.IChallengesController - **DECLARES_METHOD** -> notification.actions_handlers.IChallengesController.getSortedChallenges (Runtime class dictionary)
- notification.actions_handlers.IChallengesController - **DECLARES_METHOD** -> notification.actions_handlers.IChallengesController.isChallengeCompleted (Runtime class dictionary)
- notification.actions_handlers.IChallengesController - **DECLARES_PROPERTY** -> notification.actions_handlers.IChallengesController.systemConfig (Runtime property descriptor)
- notification.actions_handlers.IChallengesController - **DECLARES_METHOD** -> notification.actions_handlers.IChallengesController.getSoonEndingChallengesForCompletions (Runtime class dictionary)
- notification.actions_handlers.IChallengesController - **DECLARES_METHOD** -> notification.actions_handlers.IChallengesController.getNearestChallengeFinishTime (Runtime class dictionary)
- notification.actions_handlers.IChallengesController - **DECLARES_METHOD** -> notification.actions_handlers.IChallengesController.surrenderChallenge (Runtime class dictionary)
- notification.actions_handlers.IChallengesController - **DECLARES_METHOD** -> notification.actions_handlers.IChallengesController.iterChallenges (Runtime class dictionary)
- notification.actions_handlers.IChallengesController - **DECLARES_METHOD** -> notification.actions_handlers.IChallengesController.restartChallenge (Runtime class dictionary)
- notification.actions_handlers.IChallengesController - **DECLARES_METHOD** -> notification.actions_handlers.IChallengesController.getChallengeProgress (Runtime class dictionary)
- notification.actions_handlers.IChallengesController - **DECLARES_METHOD** -> notification.actions_handlers.IChallengesController.getTimeToNearestChallengeEnd (Runtime class dictionary)
- notification.actions_handlers.IChallengesController - **DECLARES_METHOD** -> notification.actions_handlers.IChallengesController.challengesAvailableForCompletions (Runtime class dictionary)
- notification.actions_handlers.IChallengesController - **DECLARES_PROPERTY** -> notification.actions_handlers.IChallengesController.isEnabled (Runtime property descriptor)
- notification.actions_handlers.IChallengesController - **DECLARES_PROPERTY** -> notification.actions_handlers.IChallengesController.activeChallengeID (Runtime property descriptor)
- notification.actions_handlers.IChallengesController - **DECLARES_METHOD** -> notification.actions_handlers.IChallengesController.availableChallenges (Runtime class dictionary)
- notification.actions_handlers.IChallengesController - **DECLARES_METHOD** -> notification.actions_handlers.IChallengesController.activateChallenge (Runtime class dictionary)
- notification.actions_handlers.IChallengesController - **DECLARES_METHOD** -> notification.actions_handlers.IChallengesController.getTimeToUpdateAvailableChallenges (Runtime class dictionary)
- notification.actions_handlers.IChallengesController - **DECLARES_METHOD** -> notification.actions_handlers.IChallengesController.getChallenge (Runtime class dictionary)
- notification.actions_handlers._BattleMattersTaskReminder - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._BattleMattersTaskReminder - **DECLARES_METHOD** -> notification.actions_handlers._BattleMattersTaskReminder.doAction (Runtime class dictionary)
- notification.actions_handlers._BattleMattersTaskReminder - **DECLARES_METHOD** -> notification.actions_handlers._BattleMattersTaskReminder.getActions (Runtime class dictionary)
- notification.actions_handlers._BattleMattersTaskReminder - **DECLARES_METHOD** -> notification.actions_handlers._BattleMattersTaskReminder.getNotType (Runtime class dictionary)
- notification.actions_handlers.CustomizationModeSource - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.actions_handlers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- notification.actions_handlers.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- notification.actions_handlers.proto_getter - **DECLARES_METHOD** -> notification.actions_handlers.proto_getter.get (Runtime class dictionary)
- notification.actions_handlers.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.actions_handlers._OpenEventBoardsHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenEventBoardsHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenEventBoardsHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenEventBoardsHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenEventBoardsHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers._OpenEventBoardsHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenEventBoardsHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenBarracksHandler - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenBarracksHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenBarracksHandler.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenBarracksHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenBarracksHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenBarracksHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenBarracksHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenNotrecruitedSysMessageHandler - **INHERITS** -> notification.actions_handlers._OpenNotrecruitedHandler (Runtime class __bases__)
- notification.actions_handlers._OpenNotrecruitedSysMessageHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenNotrecruitedSysMessageHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenMapboxSurvey - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenMapboxSurvey - **DECLARES_METHOD** -> notification.actions_handlers._OpenMapboxSurvey.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenMapboxSurvey - **DECLARES_METHOD** -> notification.actions_handlers._OpenMapboxSurvey.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenMapboxSurvey - **DECLARES_METHOD** -> notification.actions_handlers._OpenMapboxSurvey.getNotType (Runtime class dictionary)
- notification.actions_handlers._ClanInviteHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers._ClanInviteHandler - **DECLARES_METHOD** -> notification.actions_handlers._ClanInviteHandler._getInviteID (Runtime class dictionary)
- notification.actions_handlers.IWGNPSteamAccRequestController - **INHERITS** -> skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- notification.actions_handlers.IWGNPSteamAccRequestController - **DECLARES_PROPERTY** -> notification.actions_handlers.IWGNPSteamAccRequestController.statusEvents (Runtime property descriptor)
- notification.actions_handlers.IWGNPSteamAccRequestController - **DECLARES_METHOD** -> notification.actions_handlers.IWGNPSteamAccRequestController.addEmail (Runtime class dictionary)
- notification.actions_handlers.IWGNPSteamAccRequestController - **DECLARES_METHOD** -> notification.actions_handlers.IWGNPSteamAccRequestController.confirmEmail (Runtime class dictionary)
- notification.actions_handlers.IWGNPSteamAccRequestController - **DECLARES_PROPERTY** -> notification.actions_handlers.IWGNPSteamAccRequestController.emailAddedTime (Runtime property descriptor)
- notification.actions_handlers.IWGNPSteamAccRequestController - **DECLARES_METHOD** -> notification.actions_handlers.IWGNPSteamAccRequestController.getEmailStatus (Runtime class dictionary)
- notification.actions_handlers._OpenCollectionEntryHandler - **INHERITS** -> notification.actions_handlers._OpenCollectionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenCollectionEntryHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenCollectionEntryHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenCollectionEntryHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenCollectionEntryHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenAdvancedAchievementsScreen - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenAdvancedAchievementsScreen - **DECLARES_METHOD** -> notification.actions_handlers._OpenAdvancedAchievementsScreen.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenAdvancedAchievementsScreen - **DECLARES_METHOD** -> notification.actions_handlers._OpenAdvancedAchievementsScreen.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenAdvancedAchievementsScreen - **DECLARES_METHOD** -> notification.actions_handlers._OpenAdvancedAchievementsScreen.getNotType (Runtime class dictionary)
- notification.actions_handlers.AcceptPrbInviteHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.AcceptPrbInviteHandler - **DECLARES_METHOD** -> notification.actions_handlers.AcceptPrbInviteHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.AcceptPrbInviteHandler - **DECLARES_METHOD** -> notification.actions_handlers.AcceptPrbInviteHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.AcceptPrbInviteHandler - **DECLARES_PROPERTY** -> notification.actions_handlers.AcceptPrbInviteHandler.prbInvites (Runtime property descriptor)
- notification.actions_handlers.AcceptPrbInviteHandler - **DECLARES_METHOD** -> notification.actions_handlers.AcceptPrbInviteHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.AcceptPrbInviteHandler - **DECLARES_PROPERTY** -> notification.actions_handlers.AcceptPrbInviteHandler.prbDispatcher (Runtime property descriptor)
- notification.actions_handlers - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- notification.actions_handlers._ShowClanSettingsFromInvitesHandler - **INHERITS** -> notification.actions_handlers._ShowClanSettingsHandler (Runtime class __bases__)
- notification.actions_handlers._ShowClanSettingsFromInvitesHandler - **DECLARES_METHOD** -> notification.actions_handlers._ShowClanSettingsFromInvitesHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- notification.actions_handlers.BARRACKS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.ApproveFriendshipHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.ApproveFriendshipHandler - **DECLARES_METHOD** -> notification.actions_handlers.ApproveFriendshipHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.ApproveFriendshipHandler - **DECLARES_METHOD** -> notification.actions_handlers.ApproveFriendshipHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.ApproveFriendshipHandler - **DECLARES_METHOD** -> notification.actions_handlers.ApproveFriendshipHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenXpExchangeWindow - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenXpExchangeWindow - **DECLARES_METHOD** -> notification.actions_handlers._OpenXpExchangeWindow.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenXpExchangeWindow - **DECLARES_METHOD** -> notification.actions_handlers._OpenXpExchangeWindow.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenXpExchangeWindow - **DECLARES_METHOD** -> notification.actions_handlers._OpenXpExchangeWindow.getNotType (Runtime class dictionary)
- notification.actions_handlers.CancelFriendshipHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers.CancelFriendshipHandler - **DECLARES_METHOD** -> notification.actions_handlers.CancelFriendshipHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.CancelFriendshipHandler - **DECLARES_METHOD** -> notification.actions_handlers.CancelFriendshipHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.CancelFriendshipHandler - **DECLARES_METHOD** -> notification.actions_handlers.CancelFriendshipHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)
- notification.actions_handlers.INotificationWindowController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.actions_handlers.INotificationWindowController - **DECLARES_METHOD** -> notification.actions_handlers.INotificationWindowController.releasePostponed (Runtime class dictionary)
- notification.actions_handlers.INotificationWindowController - **DECLARES_METHOD** -> notification.actions_handlers.INotificationWindowController.lock (Runtime class dictionary)
- notification.actions_handlers.INotificationWindowController - **DECLARES_METHOD** -> notification.actions_handlers.INotificationWindowController.clear (Runtime class dictionary)
- notification.actions_handlers.INotificationWindowController - **DECLARES_METHOD** -> notification.actions_handlers.INotificationWindowController.isExecuting (Runtime class dictionary)
- notification.actions_handlers.INotificationWindowController - **DECLARES_METHOD** -> notification.actions_handlers.INotificationWindowController.hasLock (Runtime class dictionary)
- notification.actions_handlers.INotificationWindowController - **DECLARES_PROPERTY** -> notification.actions_handlers.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- notification.actions_handlers.INotificationWindowController - **DECLARES_METHOD** -> notification.actions_handlers.INotificationWindowController.unlock (Runtime class dictionary)
- notification.actions_handlers.INotificationWindowController - **DECLARES_METHOD** -> notification.actions_handlers.INotificationWindowController.append (Runtime class dictionary)
- notification.actions_handlers.INotificationWindowController - **DECLARES_PROPERTY** -> notification.actions_handlers.INotificationWindowController.postponedCount (Runtime property descriptor)
- notification.actions_handlers.INotificationWindowController - **DECLARES_METHOD** -> notification.actions_handlers.INotificationWindowController.isEnabled (Runtime class dictionary)
- notification.actions_handlers.INotificationWindowController - **DECLARES_METHOD** -> notification.actions_handlers.INotificationWindowController.postponeActive (Runtime class dictionary)
- notification.actions_handlers.INotificationWindowController - **DECLARES_METHOD** -> notification.actions_handlers.INotificationWindowController.hasWindow (Runtime class dictionary)
- notification.actions_handlers.ClaimRewardForPostProgression - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- notification.actions_handlers.ClaimRewardForPostProgression - **DECLARES_METHOD** -> notification.actions_handlers.ClaimRewardForPostProgression._successHandler (Runtime class dictionary)
- notification.actions_handlers.ClaimRewardForPostProgression - **DECLARES_METHOD** -> notification.actions_handlers.ClaimRewardForPostProgression._request (Runtime class dictionary)
- notification.actions_handlers.ClaimRewardForPostProgression - **DECLARES_METHOD** -> notification.actions_handlers.ClaimRewardForPostProgression._errorHandler (Runtime class dictionary)
- notification.actions_handlers._OpenConfirmEmailHandler - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenConfirmEmailHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenConfirmEmailHandler.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenConfirmEmailHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenConfirmEmailHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenConfirmEmailHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenConfirmEmailHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenBPExtraWillEndSoon - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenBPExtraWillEndSoon - **DECLARES_METHOD** -> notification.actions_handlers._OpenBPExtraWillEndSoon.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenBPExtraWillEndSoon - **DECLARES_METHOD** -> notification.actions_handlers._OpenBPExtraWillEndSoon.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenBPExtraWillEndSoon - **DECLARES_METHOD** -> notification.actions_handlers._OpenBPExtraWillEndSoon.getNotType (Runtime class dictionary)
- notification.actions_handlers._PetSystemPetAddedNotification - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._PetSystemPetAddedNotification - **DECLARES_METHOD** -> notification.actions_handlers._PetSystemPetAddedNotification.doAction (Runtime class dictionary)
- notification.actions_handlers._PetSystemPetAddedNotification - **DECLARES_METHOD** -> notification.actions_handlers._PetSystemPetAddedNotification.getActions (Runtime class dictionary)
- notification.actions_handlers._PetSystemPetAddedNotification - **DECLARES_METHOD** -> notification.actions_handlers._PetSystemPetAddedNotification.getNotType (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.actions_handlers.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getClientShields (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getCompensation (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.isEnabled (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.isYearGap (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getDivisions (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getClientRank (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getRank (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.runQuests (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.isUnset (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getDivision (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- notification.actions_handlers.IRankedBattlesController - **DECLARES_METHOD** -> notification.actions_handlers.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- notification.actions_handlers._OpenWinbackSelectableRewardViewFromQuest - **INHERITS** -> notification.actions_handlers._OpenWinbackSelectableRewardView (Runtime class __bases__)
- notification.actions_handlers._OpenWinbackSelectableRewardViewFromQuest - **DECLARES_METHOD** -> notification.actions_handlers._OpenWinbackSelectableRewardViewFromQuest.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenCustomizationStylesSection - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenCustomizationStylesSection - **DECLARES_METHOD** -> notification.actions_handlers._OpenCustomizationStylesSection.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenCustomizationStylesSection - **DECLARES_METHOD** -> notification.actions_handlers._OpenCustomizationStylesSection.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenCustomizationStylesSection - **DECLARES_METHOD** -> notification.actions_handlers._OpenCustomizationStylesSection.getNotType (Runtime class dictionary)
- notification.actions_handlers._AcceptClanAppHandler - **INHERITS** -> notification.actions_handlers._ClanAppHandler (Runtime class __bases__)
- notification.actions_handlers._AcceptClanAppHandler - **DECLARES_METHOD** -> notification.actions_handlers._AcceptClanAppHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._AcceptClanAppHandler - **DECLARES_METHOD** -> notification.actions_handlers._AcceptClanAppHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers._AcceptClanAppHandler - **DECLARES_METHOD** -> notification.actions_handlers._AcceptClanAppHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- notification.actions_handlers.ShowFortBattleResultsHandler - **INHERITS** -> notification.actions_handlers._ShowArenaResultHandler (Runtime class __bases__)
- notification.actions_handlers.ShowFortBattleResultsHandler - **DECLARES_METHOD** -> notification.actions_handlers.ShowFortBattleResultsHandler._updateNotification (Runtime class dictionary)
- notification.actions_handlers.ShowFortBattleResultsHandler - **DECLARES_METHOD** -> notification.actions_handlers.ShowFortBattleResultsHandler._showWindow (Runtime class dictionary)
- notification.actions_handlers.ShowFortBattleResultsHandler - **DECLARES_METHOD** -> notification.actions_handlers.ShowFortBattleResultsHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._ShowClanSettingsHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- notification.actions_handlers._ShowClanSettingsHandler - **DECLARES_METHOD** -> notification.actions_handlers._ShowClanSettingsHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers._ShowClanSettingsHandler - **DECLARES_METHOD** -> notification.actions_handlers._ShowClanSettingsHandler.getActions (Runtime class dictionary)
- notification.actions_handlers - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- notification.actions_handlers._OpenChapterChoiceView - **INHERITS** -> notification.actions_handlers._OpenBattlePassProgressionView (Runtime class __bases__)
- notification.actions_handlers._OpenChapterChoiceView - **DECLARES_METHOD** -> notification.actions_handlers._OpenChapterChoiceView.getNotType (Runtime class dictionary)
- notification.actions_handlers._ShowClanSettingsFromAppsHandler - **INHERITS** -> notification.actions_handlers._ShowClanSettingsHandler (Runtime class __bases__)
- notification.actions_handlers._ShowClanSettingsFromAppsHandler - **DECLARES_METHOD** -> notification.actions_handlers._ShowClanSettingsFromAppsHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenPrestigeOnboardingWindow - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenPrestigeOnboardingWindow - **DECLARES_METHOD** -> notification.actions_handlers._OpenPrestigeOnboardingWindow.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenPrestigeOnboardingWindow - **DECLARES_METHOD** -> notification.actions_handlers._OpenPrestigeOnboardingWindow.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenPrestigeOnboardingWindow - **DECLARES_METHOD** -> notification.actions_handlers._OpenPrestigeOnboardingWindow.getNotType (Runtime class dictionary)
- notification.actions_handlers._OpenNotrecruitedHandler - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- notification.actions_handlers._OpenNotrecruitedHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenNotrecruitedHandler.doAction (Runtime class dictionary)
- notification.actions_handlers._OpenNotrecruitedHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenNotrecruitedHandler.getActions (Runtime class dictionary)
- notification.actions_handlers._OpenNotrecruitedHandler - **DECLARES_METHOD** -> notification.actions_handlers._OpenNotrecruitedHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.ActionHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.ActionHandler - **DECLARES_METHOD** -> notification.actions_handlers.ActionHandler.getActions (Runtime class dictionary)
- notification.actions_handlers.ActionHandler - **DECLARES_METHOD** -> notification.actions_handlers.ActionHandler.handleAction (Runtime class dictionary)
- notification.actions_handlers.ActionHandler - **DECLARES_METHOD** -> notification.actions_handlers.ActionHandler.getNotType (Runtime class dictionary)
- notification.actions_handlers.FORTIFICATION_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- notification.actions_handlers.SFViewLoadParams - **DECLARES_PROPERTY** -> notification.actions_handlers.SFViewLoadParams.uiImpl (Runtime property descriptor)
- notification.actions_handlers.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.getCredentials (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.getRegionCode (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.getServerSettings (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext - **DECLARES_PROPERTY** -> notification.actions_handlers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.setCredentials (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.update (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.setServerSettings (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.clear (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- notification.actions_handlers.ILobbyContext - **DECLARES_PROPERTY** -> notification.actions_handlers.ILobbyContext.collectUiStats (Runtime property descriptor)
- notification.actions_handlers.ILobbyContext - **DECLARES_METHOD** -> notification.actions_handlers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)