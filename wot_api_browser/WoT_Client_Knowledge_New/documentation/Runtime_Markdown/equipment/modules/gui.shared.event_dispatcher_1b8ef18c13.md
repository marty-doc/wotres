# gui.shared.event_dispatcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.event_dispatcher
- **Objects:** 350
- **Updated:** 2026-12-02 11:16:26

## Objects

### gui.shared.event_dispatcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/event_dispatcher.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 393, 
  "attribute_names": [
    "AccountSettingsHelper", 
    "AsyncReturn", 
    "BOOSTER_CONSTANTS", 
    "BoosterActivator", 
    "BrowserLobbyTopState", 
    "CLANS_ALIASES", 
    "CREW_WELCOME_SCREEN_BATTLES_COUNT", 
    "CTRL_ENTITY_TYPE", 
    "CongratsWindow", 
    "Currency", 
    "DIALOG_BUTTON_ID", 
    "DialogsInterface", 
    "DisplayFlags", 
    "EPICBATTLES_ALIASES", 
    "EVENT_BUS_SCOPE", 
    "EventNotificationCommand", 
    "ExitFromShellsConfirm", 
    "GUI_SETTINGS", 
    "GameSeasonType", 
    "GuiImplViewLoadParams", 
    "GuiSettingsBehavior", 
    "HeroTankPreviewAppearance", 
    "I18nConfirmDialogMeta", 
    "I18nInfoDialogMeta", 
    "IAppLoader", 
    "IBattlePassController", 
    "IBoostersController", 
    "IBrowserController", 
    "IClanNotificationController", 
    "ICollectionsSystemController", 
    "IGoodiesCache", 
    "IGuiLoader", 
    "IHeroTankController", 
    "IItemsCache", 
    "ILimitedUIController", 
    "ILobbyContext", 
    "IMarathonEventsController", 
    "INotificationWindowController", 
    "IPetSystemController", 
    "IReferralProgramController", 
    "ISeniorityAwardsController", 
    "ITEM_TYPES", 
    "IntroKeys", 
    "LOG_WARNING", 
    "LUI_RULES", 
    "LobbyNotificationWindow", 
    "LobbyWindow", 
    "MAPBOX_ALIASES", 
    "MONEY_UNDEFINED", 
    "Money", 
    "NAMES", 
    "NO_SLOT", 
    "NO_TANKMAN", 
    "NO_VEHICLE_ID", 
    "NotificationEvent", 
    "PERSONAL_MISSIONS_ALIASES", 
    "PM_BRANCH", 
    "PREBATTLE_ACTION_NAME", 
    "PrbAction", 
    "QUESTS_ALIASES", 
    "R", 
    "RANKEDBATTLES_ALIASES", 
    "REQ_CRITERIA", 
    "RefillShells", 
    "RentType", 
    "SFViewLoadParams", 
    "SFWindow", 
    "STORAGE_CONSTANTS", 
    "ScopeTemplates", 
    "SellModuleMeta", 
    "SettingsTabIndex", 
    "SoftException", 
    "Steam", 
    "SystemMessages", 
    "TROPHIES_ACHIEVEMENT_ID", 
    "TankSetupConfirmDialog", 
    "TankSetupExitConfirmDialog", 
    "URLMacros", 
    "VIEW_ALIAS", 
    "ViewFlags", 
    "ViewKey", 
    "Window", 
    "WindowFlags", 
    "WindowLayer", 
    "WindowNotificationCommand", 
    "WindowStatus", 
    "_doPurchaseOffer", 
    "_getModuleInfoViewName", 
    "_killOldView", 
    "_logger", 
    "_purchaseOffer", 
    "_queueAvailableSeniorityRewards", 
    "_queueSeniorityExtraRewards", 
    "absolute_import", 
    "adisp", 
    "animateHangar", 
    "attrgetter", 
    "backport", 
    "changeAppResolution", 
    "closeViewsWithFlags", 
    "dependency", 
    "events", 
    "findAndLoadWindow", 
    "first", 
    "g_clanCache", 
    "g_eventBus", 
    "getBuyBattlePassUrl", 
    "getBuyCollectibleVehiclesUrl", 
    "getClanQuestURL", 
    "getClientControlledCloseCtx", 
    "getNationLessName", 
    "getParentWindow", 
    "getPlayerSeniorityAwardsUrl", 
    "getReferralProgramURL", 
    "getSettingsWindowAlias", 
    "getShopURL", 
    "getTelecomRentVehicleUrl", 
    "getUniqueViewName", 
    "getUserName", 
    "getViewName", 
    "goToHeroTankOnScene", 
    "hideBattleResults", 
    "hideSquadWindow", 
    "hideVehiclePreview", 
    "hideWebBrowser", 
    "hideWebBrowserOverlay", 
    "isPopupsWindowsOpenDisabled", 
    "logging", 
    "mayObtainForMoney", 
    "mayObtainWithMoneyExchange", 
    "notifyBattleResultsPosted", 
    "openManualPage", 
    "openPaymentLink", 
    "openPetEventFullscreenWindow", 
    "parseIntCompactDescr", 
    "pointcutable", 
    "requestProfile", 
    "runSalesChain", 
    "selectVehicleInHangar", 
    "shouldRedirectToSteamInfoPage", 
    "showAccelerateCrewTrainingDialog", 
    "showAchievementCustomisationEditView", 
    "showAchievementEditView", 
    "showActiveTestConfirmDialog", 
    "showAdvancedAchievementsCatalogView", 
    "showAdvancedAchievementsRewardView", 
    "showAdvancedAchievementsView", 
    "showAlternateConfigurationDialog", 
    "showAmmunitionSetupView", 
    "showAnimatedDogTags", 
    "showAttachmentsSetPreview", 
    "showAwardWindow", 
    "showBadgeInvoiceAwardWindow", 
    "showBadges", 
    "showBarracks", 
    "showBattleAbilitiesConfirmDialog", 
    "showBattleBoosterBuyDialog", 
    "showBattleBoosterSellDialog", 
    "showBattleMattersReward", 
    "showBattlePass", 
    "showBattlePassActivateChapterConfirmDialog", 
    "showBattlePassAwardsWindow", 
    "showBattlePassHowToEarnPointsView", 
    "showBattlePassRewardsSelectionWindow", 
    "showBattlePassStyleProgressionPreview", 
    "showBattlePassTankmenVoiceover", 
    "showBattlePassVehicleAwardWindow", 
    "showBattleResultsWindow", 
    "showBlueprintView", 
    "showBlueprintsExchangeOverlay", 
    "showBlueprintsSalePage", 
    "showBonusDelayedConfirmationDialog", 
    "showBoosterActivateDialog", 
    "showBoostersActivation", 
    "showBrowserOverlayView", 
    "showBubbleTooltip", 
    "showBuyBattlePassOverlay", 
    "showBuyGoldForRentWebOverlay", 
    "showBuyModuleDialog", 
    "showBuyProductOverlay", 
    "showChallengesActionConfirmDialog", 
    "showChallengesAwardsWindow", 
    "showChangeCrewMember", 
    "showChangeVehicleNationDialog", 
    "showClanInvitesWindow", 
    "showClanPersonalInvitesWindow", 
    "showClanProfileWindow", 
    "showClanQuestWindow", 
    "showClanSearchWindow", 
    "showClanSendInviteWindow", 
    "showCollectibleVehicles", 
    "showCollectionAwardsWindow", 
    "showCollectionItemPreviewWindow", 
    "showCollectionWindow", 
    "showCollectionsIntro", 
    "showCollectionsMainPage", 
    "showCollector20RewardWindow", 
    "showCompareAmmunitionSelectorView", 
    "showConfigurableShopVehiclePreview", 
    "showConfigurableVehiclePreview", 
    "showCongrats", 
    "showConversionAwardsView", 
    "showCrewAboutView", 
    "showCrewPostProgressionView", 
    "showCrystalWindow", 
    "showCustomizationRarityAwardScreen", 
    "showDailyExpPageView", 
    "showDashboardView", 
    "showDeconstructionDeviceDialog", 
    "showDeconstructionDeviceWindow", 
    "showDeconstructionMultDeviceDialog", 
    "showDedicationRewardWindow", 
    "showDelayedReward", 
    "showDestroyPairModificationsDialog", 
    "showDialog", 
    "showDogTagCustomizationConfirmDialog", 
    "showDogTags", 
    "showDynamicButtonInfoDialogBuilder", 
    "showEasyTankEquipScreen", 
    "showEliteWindow", 
    "showEpicBattlesAfterBattleWindow", 
    "showEpicBattlesPrimeTimeWindow", 
    "showEpicRewardsSelectionWindow", 
    "showExchangeCurrencyWindow", 
    "showExchangeCurrencyWindowModal", 
    "showExchangeFreeXPWindow", 
    "showExchangeGoldWindow", 
    "showExchangeToApplyEasyTankEquipDialog", 
    "showExchangeXPDialogWindow", 
    "showExchangeXPWindow", 
    "showExitFromShellsDialog", 
    "showFillAllPerksDialog", 
    "showFrontlineAwards", 
    "showFrontlineConfirmDialog", 
    "showFrontlineInfoWindow", 
    "showFrontlinePostBattleResultsWindow", 
    "showFrontlineWelcomeWindow", 
    "showGoodieInfo", 
    "showHangar", 
    "showHeroTankPreview", 
    "showIdleCrewBonusDialog", 
    "showJunkTankmen", 
    "showJunkTankmenConversion", 
    "showLegacyBattleResultsWindow", 
    "showLobbyMenu", 
    "showLootBox", 
    "showLootBoxBuyWindow", 
    "showLootBoxEntry", 
    "showMapboxAward", 
    "showMapboxIntro", 
    "showMapboxPrimeTimeWindow", 
    "showMapboxSurvey", 
    "showMapsBlacklistView", 
    "showMapsTrainingPage", 
    "showMapsTrainingQueue", 
    "showMapsTrainingResultsWindow", 
    "showMarathonRewardScreen", 
    "showMarathonVehiclePreview", 
    "showMentorAssignment", 
    "showMissionAwardWindow", 
    "showMissionHubIntroWindow", 
    "showModeSelectorWindow", 
    "showModuleInfo", 
    "showMultiAwardWindow", 
    "showNeedRepairDialog", 
    "showOfferGiftDialog", 
    "showOfferGiftVehiclePreview", 
    "showOfferGiftsWindow", 
    "showOfferRewardWindow", 
    "showOnboardingView", 
    "showOptDeviceCommonWindowDialog", 
    "showOptionalDeviceDemount", 
    "showOptionalDeviceDemountFromSlot", 
    "showOptionalDeviceDemountSinglePrice", 
    "showOptionalDeviceDestroy", 
    "showPEWelcomeScreen", 
    "showPM30IntroWindow", 
    "showPM30OperationAssemblingVideoWindow", 
    "showPMAdvancedRewardsWindow", 
    "showPersonalCase", 
    "showPersonalMissionCampaignSelectorWindow", 
    "showPersonalMissionChain", 
    "showPersonalMissionMainWindow", 
    "showPersonalMissionsQuestAwardScreen", 
    "showPersonalReservesInfomationScreen", 
    "showPersonalReservesIntro", 
    "showPetEventView", 
    "showPetInfoPage", 
    "showPetStorageView", 
    "showPiggyBankView", 
    "showPlatoonInfoDialog", 
    "showPlatoonWarningDialog", 
    "showPostProgressionPairModDialog", 
    "showPostProgressionResearchDialog", 
    "showPrebattleHintsConfirmWindow", 
    "showPrebattleHintsWindow", 
    "showPreformattedDialog", 
    "showProfileWindow", 
    "showProgressionRequiredStyleUnlockedWindow", 
    "showProgressiveItemsRewardWindow"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.AccountSettingsHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "isWelcomeScreenShown", 
    "settingsCore", 
    "welcomeScreenShown"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.event_dispatcher.AccountSettingsHelper.isWelcomeScreenShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, screen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.AccountSettingsHelper"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### gui.shared.event_dispatcher.AccountSettingsHelper.welcomeScreenShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, screen)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.AccountSettingsHelper"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### gui.shared.event_dispatcher.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### gui.shared.event_dispatcher.BoosterActivator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getMsgCtx", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.goodies.BoosterProcessor"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.BoosterActivator._getMsgCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.BoosterActivator"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.BoosterActivator._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.BoosterActivator"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.event_dispatcher.BoosterActivator._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.BoosterActivator"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.CLANS_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "CLAN_PERSONAL_INVITES_VIEW_ALIAS", 
    "CLAN_PERSONAL_INVITES_WINDOW_PY", 
    "CLAN_PERSONAL_INVITES_WINDOW_UI", 
    "CLAN_PROFILE_GLOBALMAP_INFO_VIEW_ALIAS", 
    "CLAN_PROFILE_GLOBALMAP_INFO_VIEW_LINKAGE", 
    "CLAN_PROFILE_GLOBALMAP_PROMO_VIEW_ALIAS", 
    "CLAN_PROFILE_GLOBALMAP_PROMO_VIEW_LINKAGE", 
    "CLAN_PROFILE_GLOBALMAP_VIEW_ALIAS", 
    "CLAN_PROFILE_GLOBALMAP_VIEW_LINKAGE", 
    "CLAN_PROFILE_INVITES_VIEW_ALIAS", 
    "CLAN_PROFILE_INVITES_VIEW_LINKAGE", 
    "CLAN_PROFILE_INVITES_WINDOW_PY", 
    "CLAN_PROFILE_MAIN_WINDOW_PY", 
    "CLAN_PROFILE_MAIN_WINDOW_UI", 
    "CLAN_PROFILE_PERSONNEL_VIEW_ALIAS", 
    "CLAN_PROFILE_PERSONNEL_VIEW_LINKAGE", 
    "CLAN_PROFILE_PROVINCE_RENDERER", 
    "CLAN_PROFILE_REQUESTS_VIEW_ALIAS", 
    "CLAN_PROFILE_REQUESTS_VIEW_LINKAGE", 
    "CLAN_PROFILE_SELF_PROVINCE_RENDERER", 
    "CLAN_PROFILE_SEND_INVITES_WINDOW_PY", 
    "CLAN_PROFILE_STRONGHOLDS_VIEW_ALIAS", 
    "CLAN_PROFILE_STRONGHOLDS_VIEW_LINKAGE", 
    "CLAN_PROFILE_SUMMARY_VIEW_ALIAS", 
    "CLAN_PROFILE_SUMMARY_VIEW_LINKAGE", 
    "CLAN_PROFILE_TABLE_STATISTICS_VIEW_ALIAS", 
    "CLAN_PROFILE_TABLE_STATISTICS_VIEW_LINKAGE", 
    "CLAN_SEARCH_INFO_PY", 
    "CLAN_SEARCH_WINDOW_PY", 
    "INVITE_WINDOW_DUMMY_NO_ACTUAL", 
    "INVITE_WINDOW_DUMMY_NO_EXPIRED", 
    "INVITE_WINDOW_DUMMY_NO_INVITES_ACTUAL", 
    "INVITE_WINDOW_DUMMY_NO_INVITES_ALL", 
    "INVITE_WINDOW_DUMMY_NO_INVITES_EXPIRED", 
    "INVITE_WINDOW_DUMMY_NO_INVITES_PROCESSED", 
    "INVITE_WINDOW_DUMMY_NO_PERSONAL_INVITES", 
    "INVITE_WINDOW_DUMMY_NO_PROCESSED", 
    "INVITE_WINDOW_DUMMY_SERVER_ERROR", 
    "INVITE_WINDOW_FILTER_ACTUAL", 
    "INVITE_WINDOW_FILTER_ALL", 
    "INVITE_WINDOW_FILTER_EXPIRED", 
    "INVITE_WINDOW_FILTER_PROCESSED", 
    "INVITE_WINDOW_INVITES_FILTERS", 
    "INVITE_WINDOW_REQUESTS_FILTERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.shared.event_dispatcher.CongratsWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.DisplayFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DISABLERESPONSIVECONTENTPOSITION", 
    "RESPONSIVECLOSEPOSITION", 
    "RESPONSIVEHEADER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.DisplayFlags._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.DisplayFlags"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.ExitFromShellsConfirm

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_ExitFromShellsConfirm__rollBack", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getAdditionalData", 
    "_onCancelClicked", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells"
  ]
}

**Additional Topics:** Ballistics and Shells, Events and Handlers, User Interface

### gui.shared.event_dispatcher.ExitFromShellsConfirm._getAdditionalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.ExitFromShellsConfirm"
}

**Additional Topics:** Ballistics and Shells, Events and Handlers, User Interface

### gui.shared.event_dispatcher.ExitFromShellsConfirm._onCancelClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.ExitFromShellsConfirm"
}

**Additional Topics:** Ballistics and Shells, Events and Handlers, User Interface

### gui.shared.event_dispatcher.ExitFromShellsConfirm._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.ExitFromShellsConfirm"
}

**Additional Topics:** Ballistics and Shells, Events and Handlers, User Interface

### gui.shared.event_dispatcher.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.event_dispatcher.HeroTankPreviewAppearance

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "refreshVehicle", 
    "vehicleEntityID"
  ], 
  "bases": [
    "CurrentVehicle.PreviewAppearance"
  ]
}

**Additional Topics:** User Interface, Vehicle Customization, Events and Handlers, Vehicles

### gui.shared.event_dispatcher.HeroTankPreviewAppearance.refreshVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.HeroTankPreviewAppearance"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Customization, Events and Handlers

### gui.shared.event_dispatcher.HeroTankPreviewAppearance.vehicleEntityID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.HeroTankPreviewAppearance"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles, BigWorld Engine, Vehicle Customization

### gui.shared.event_dispatcher.I18nConfirmDialogMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nDialogMeta"
  ]
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Events and Handlers

### gui.shared.event_dispatcher.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Events and Handlers

### gui.shared.event_dispatcher.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IBoostersController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getExpirableBoosters", 
    "isGameModeSupported", 
    "onBoostersDataUpdate", 
    "onClanReserveTick", 
    "onGameModeStatusChange", 
    "onPersonalReserveTick", 
    "selectRandomBattle", 
    "setCardHintSeenFor", 
    "shouldShowOnBoardingCardHint"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IBoostersController.getExpirableBoosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IBoostersController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IBoostersController.isGameModeSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IBoostersController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IBoostersController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IBoostersController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IBoostersController.setCardHintSeenFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IBoostersController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IBoostersController.shouldShowOnBoardingCardHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boosterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IBoostersController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IClanNotificationController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getCounters", 
    "resetCounters", 
    "setCounters"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Clans and Team Play, Entities and Components, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IClanNotificationController.getCounters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IClanNotificationController"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Entities and Components, Events and Handlers

### gui.shared.event_dispatcher.IClanNotificationController.resetCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IClanNotificationController"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Entities and Components, Events and Handlers

### gui.shared.event_dispatcher.IClanNotificationController.setCounters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IClanNotificationController"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play, Entities and Components, Events and Handlers

### gui.shared.event_dispatcher.ICollectionsSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "cache", 
    "getCollection", 
    "getCollectionByName", 
    "getCollectionIDs", 
    "getCollectionItem", 
    "getCollections", 
    "getLinkedCollections", 
    "getMaxItemCount", 
    "getMaxProgressItemCount", 
    "getNewCollectionItemCount", 
    "getNewLinkedCollectionsItemCount", 
    "getReceivedItemCount", 
    "getReceivedProgressItemCount", 
    "isCollectionCompleted", 
    "isEnabled", 
    "isItemReceived", 
    "isRelatedEventActive", 
    "isRewardReceived", 
    "onAvailabilityChanged", 
    "onBalanceUpdated", 
    "onServerSettingsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.ICollectionsSystemController.cache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.ICollectionsSystemController.getCollection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.ICollectionsSystemController.getCollectionByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.ICollectionsSystemController.getCollectionIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.ICollectionsSystemController.getCollectionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.ICollectionsSystemController.getCollections

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.ICollectionsSystemController.getLinkedCollections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.ICollectionsSystemController.getMaxItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.ICollectionsSystemController.getMaxProgressItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.ICollectionsSystemController.getNewCollectionItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.ICollectionsSystemController.getNewLinkedCollectionsItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.ICollectionsSystemController.getReceivedItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.ICollectionsSystemController.getReceivedProgressItemCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.ICollectionsSystemController.isCollectionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.ICollectionsSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.ICollectionsSystemController.isItemReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.ICollectionsSystemController.isRelatedEventActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.ICollectionsSystemController.isRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, collectionId, requiredCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.ICollectionsSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "addPetDev", 
    "addSynergyDev", 
    "buyPet", 
    "canInteractInHangar", 
    "changePet", 
    "checkBonusCapsForPetBonus", 
    "commandSender", 
    "getActiveEvent", 
    "getActivePet", 
    "getAvailableBonuses", 
    "getAvailableNames", 
    "getBonusConfig", 
    "getGeneralConfig", 
    "getPetEventConfig", 
    "getPetIDInHangar", 
    "getPetSynergyConfig", 
    "getPetsConfig", 
    "getPetsPromoConfig", 
    "getStateBehavior", 
    "getUnlockedAndPromoPets", 
    "getUnlockedPets", 
    "haveActivePromotion", 
    "isEnabled", 
    "isFirstClickEnable", 
    "isInEventFullscreen", 
    "isInStorage", 
    "isPetInHangarPromoting", 
    "onStorageEntered", 
    "onStorageExited", 
    "onUpdateActivePet", 
    "onUpdateAppliedBonus", 
    "onUpdateCanInteractInHangar", 
    "onUpdateEventData", 
    "onUpdatePrefab", 
    "onUpdateSynergy", 
    "onUpdateUnlockedPetsIDs", 
    "petInHangar", 
    "petProxy", 
    "requester", 
    "selectActivePet", 
    "selectPetName", 
    "selectPetStateBehavior", 
    "sendFirstClick", 
    "showEventView", 
    "storageProxy"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.addPetDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.addSynergyDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.buyPet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.canInteractInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.event_dispatcher.IPetSystemController.changePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.checkBonusCapsForPetBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.commandSender

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.getActiveEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.getActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.getAvailableBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.getAvailableNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.getBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.getGeneralConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.getPetEventConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.getPetIDInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.event_dispatcher.IPetSystemController.getPetSynergyConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.getPetsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.getPetsPromoConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.getStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.getUnlockedAndPromoPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.getUnlockedPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.haveActivePromotion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Animation, Entities and Components, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IPetSystemController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.isFirstClickEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.isInEventFullscreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.isInStorage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.isPetInHangarPromoting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.event_dispatcher.IPetSystemController.onStorageEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.onStorageExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.petInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.event_dispatcher.IPetSystemController.petProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IPetSystemController.selectActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.selectPetName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID, nameID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.selectPetStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateBehavior)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.sendFirstClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.showEventView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Platform and System Integration

### gui.shared.event_dispatcher.IPetSystemController.storageProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IPetSystemController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Platform and System Integration

### gui.shared.event_dispatcher.IReferralProgramController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getBubbleCount", 
    "isEnabled", 
    "isFirstIndication", 
    "isNewReferralSeason", 
    "onReferralProgramUpdated", 
    "onReferralStateChanged", 
    "setReferralHardDisabled", 
    "updateBubble"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IReferralProgramController.getBubbleCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IReferralProgramController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IReferralProgramController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IReferralProgramController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IReferralProgramController.isFirstIndication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IReferralProgramController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IReferralProgramController.isNewReferralSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.IReferralProgramController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IReferralProgramController.setReferralHardDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDisabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IReferralProgramController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IReferralProgramController.updateBubble

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IReferralProgramController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.event_dispatcher.ISeniorityAwardsController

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

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.event_dispatcher.ISeniorityAwardsController.claimReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### gui.shared.event_dispatcher.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### gui.shared.event_dispatcher.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.event_dispatcher.ISeniorityAwardsController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### gui.shared.event_dispatcher.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### gui.shared.event_dispatcher.ISeniorityAwardsController.getCategoryForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.event_dispatcher.ISeniorityAwardsController.getSACoin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.event_dispatcher.ISeniorityAwardsController.getSeniorityLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (completedQuests, regexp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.event_dispatcher.ISeniorityAwardsController.getTestGroupForQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.event_dispatcher.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.event_dispatcher.ISeniorityAwardsController.getVehicleSelectionRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### gui.shared.event_dispatcher.ISeniorityAwardsController.getVehiclesForSelectionCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### gui.shared.event_dispatcher.ISeniorityAwardsController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.event_dispatcher.ISeniorityAwardsController.isEligibleToReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### gui.shared.event_dispatcher.ISeniorityAwardsController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.event_dispatcher.ISeniorityAwardsController.isEntryPointEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.event_dispatcher.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Social Features and Communication

### gui.shared.event_dispatcher.ISeniorityAwardsController.isNeedToShowRewardNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### gui.shared.event_dispatcher.ISeniorityAwardsController.isNotificationBlocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Social Features and Communication

### gui.shared.event_dispatcher.ISeniorityAwardsController.isNotificationClockOn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Social Features and Communication

### gui.shared.event_dispatcher.ISeniorityAwardsController.isRewardReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### gui.shared.event_dispatcher.ISeniorityAwardsController.isVehicleSelectionAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### gui.shared.event_dispatcher.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleRewardId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.event_dispatcher.ISeniorityAwardsController.markRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### gui.shared.event_dispatcher.ISeniorityAwardsController.maxCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.event_dispatcher.ISeniorityAwardsController.pendingReminderTimestamp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.event_dispatcher.ISeniorityAwardsController.rewardCategory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### gui.shared.event_dispatcher.ISeniorityAwardsController.showRewardHangarNotification

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.event_dispatcher.ISeniorityAwardsController.testGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.event_dispatcher.ISeniorityAwardsController.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.event_dispatcher.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.event_dispatcher.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.event_dispatcher.ISeniorityAwardsController.vehicleSelectionToken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### gui.shared.event_dispatcher.ISeniorityAwardsController.yearTier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.event_dispatcher.ISeniorityAwardsController.yearsInGame

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.ISeniorityAwardsController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### gui.shared.event_dispatcher.IntroKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "OPERATION_INTRO_VIEW", 
    "PM3_MAIN_INTRO_VIEW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.IntroKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.IntroKeys"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Logging and Diagnostics

### gui.shared.event_dispatcher.LobbyWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_LobbyWindow__appLoader", 
    "_LobbyWindow__gui", 
    "_LobbyWindow__loadedWindowPredicate", 
    "_getParent", 
    "getInstances"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.LobbyWindow._LobbyWindow__loadedWindowPredicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.LobbyWindow"
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.LobbyWindow._getParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent, content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.LobbyWindow"
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.LobbyWindow.getInstances

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.LobbyWindow"
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.MAPBOX_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "MAPBOX_PRIME_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.NO_TANKMAN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.event_dispatcher.PM_BRANCH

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

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.shared.event_dispatcher.PrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.QUESTS_ALIASES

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

**Additional Topics:** Events and Handlers, User Interface, Missions and Objectives

### gui.shared.event_dispatcher.RANKEDBATTLES_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 210, 
  "attribute_names": [
    "ANIM_ACHIEVE_LADDER_POINT", 
    "ANIM_SHIELD_FULL_RENEW", 
    "ANIM_SHIELD_LOSE", 
    "ANIM_SHIELD_LOSE_FROM_FULL", 
    "ANIM_SHIELD_LOSE_STEP", 
    "ANIM_SHIELD_LOSE_STEP_FROM_FULL", 
    "ANIM_SHIELD_NOT_FULL", 
    "ANIM_SHIELD_ONE_RANK_STATES", 
    "ANIM_SHIELD_RENEW", 
    "AWARD_VIEW_DIVISION_STATE", 
    "AWARD_VIEW_LEAGUE_STATE", 
    "AWARD_VIEW_QUAL_BATTLES_STATE", 
    "AWARD_VIEW_QUAL_STATE", 
    "AWARD_VIEW_RANK_STATE", 
    "BACKGROUNDS", 
    "BACKGROUND_STATE_LOSE", 
    "BACKGROUND_STATE_NOTEFFECTIVE", 
    "BACKGROUND_STATE_TOP", 
    "BACKGROUND_STATE_TOP2", 
    "BATTLE_RESULTS_NEGATIVE_STATE", 
    "BATTLE_RESULTS_NORMAL_STATE", 
    "BATTLE_RESULTS_POSITIVE_STATE", 
    "BATTLE_RESULTS_SUB_TASK_UI", 
    "BLINK_BACKGROUND_SHOW", 
    "CURRENT", 
    "DIVISIONS_BRONZE", 
    "DIVISIONS_CLASSIFICATION", 
    "DIVISIONS_GOLD", 
    "DIVISIONS_ORDER", 
    "DIVISIONS_SILVER", 
    "DIVISION_RECEIVE_STATE", 
    "FINAL", 
    "FIRST_RANK_LOST_STATE", 
    "FIRST_RANK_REACHIVE_STATE", 
    "FIRST_RANK_RECEIVE_STATE", 
    "FUTURE", 
    "GUI_RB_INPUT_ANIMATION_01", 
    "GUI_RB_INPUT_ANIMATION_02", 
    "GUI_RB_INPUT_ANIMATION_03", 
    "GUI_RB_INPUT_RANK", 
    "GUI_RB_INPUT_RANK_BACK", 
    "GUI_RB_INPUT_RANK_MAX", 
    "GUI_RB_INPUT_RULE", 
    "LEAGUE_DECREASE_STATE", 
    "LEAGUE_IDLE_STATE", 
    "LEAGUE_INCREASE_STATE", 
    "LEAGUE_RECEIVE_STATE", 
    "LEAGUE_UPDATE_STATE", 
    "NEW_RANK_CONGRAT_STATE", 
    "NON_NEGATIVE_STANDOFFS", 
    "PAST_COMPLETED", 
    "PAST_MISSED", 
    "QUALIFICATION_REWARDS_VIEW_ALIAS", 
    "QUAL_DIVISION_FINISHED_STATE", 
    "QUAL_IDLE_STATE", 
    "RANKED_AWARD_RENDERER_ALIAS", 
    "RANKED_BATTLES_AWARD", 
    "RANKED_BATTLES_AWARD_UI", 
    "RANKED_BATTLES_BATTLE_RESULTS", 
    "RANKED_BATTLES_BATTLE_RESULTS_UI", 
    "RANKED_BATTLES_DIVISIONS_PROGRESS_UI", 
    "RANKED_BATTLES_DIVISIONS_QUALIFICATION_UI", 
    "RANKED_BATTLES_DIVISIONS_VIEW_UI", 
    "RANKED_BATTLES_INFO_ALIAS", 
    "RANKED_BATTLES_INTRO_ALIAS", 
    "RANKED_BATTLES_LEAGUES_VIEW_UI", 
    "RANKED_BATTLES_PAGE_ALIAS", 
    "RANKED_BATTLES_PAGE_SEASON_OFF_ALIAS", 
    "RANKED_BATTLES_RAITING_ALIAS", 
    "RANKED_BATTLES_RANG_REWARDS_UI", 
    "RANKED_BATTLES_REWARDS_LEAGUES_UI", 
    "RANKED_BATTLES_REWARDS_RANKS_UI", 
    "RANKED_BATTLES_REWARDS_SEASON_OFF_ALIAS", 
    "RANKED_BATTLES_REWARDS_UI", 
    "RANKED_BATTLES_REWARDS_YEAR_UI", 
    "RANKED_BATTLES_REWARD_LEAGUE_RENDERER_UI", 
    "RANKED_BATTLES_REWARD_RANK_RENDERER_UI", 
    "RANKED_BATTLES_SEASON_COMPLETE", 
    "RANKED_BATTLES_SEASON_COMPLETE_UI", 
    "RANKED_BATTLES_SEASON_GAP_VIEW_UI", 
    "RANKED_BATTLES_SHOP_ALIAS", 
    "RANKED_BATTLES_UNREACHABLE_VIEW_ALIAS", 
    "RANKED_BATTLES_UNREACHABLE_VIEW_UI", 
    "RANKED_BATTLES_VIEW_ALIAS", 
    "RANKED_BATTLES_WEB_SEASON_GAP_ALIAS", 
    "RANKED_BATTLES_YEAR_RAITING_ALIAS", 
    "RANKED_BATTLE_PRIME_TIME", 
    "RANKED_BATTLE_RESULTS_WIDGET", 
    "RANKED_BATTLE_SHOP_LANDING", 
    "RANKED_BATTLE_YEAR_RATING_LANDING", 
    "RANKED_SEASON_AWARDS_RENDERER_ALIAS", 
    "RANKED_WEB_OVERLAY", 
    "RANK_ANIMATED_STATES", 
    "RANK_IDLE_STATE", 
    "RANK_INIT_STATE", 
    "RANK_LEFT_BACK_FLASH_STATES", 
    "RANK_LOST_STATE", 
    "RANK_REACHIVE_STATE", 
    "RANK_RECEIVE_STATE", 
    "SCORE_COUNTER_CHANGE", 
    "SEASON_COMPLETE_VIEW_DIVISION_STATE", 
    "SEASON_COMPLETE_VIEW_LEAGUE_STATE", 
    "SEASON_GAP_VIEW_DIVISION_STATE", 
    "SEASON_GAP_VIEW_LEAGUE_STATE", 
    "SHIELD_ANIMATED_STATES", 
    "SHIELD_COUNTER_CHANGE_STATES", 
    "SHIELD_DISABLED", 
    "SHIELD_ENABLED", 
    "SHIELD_END_NOT_VISIBLE_STATES", 
    "SHIELD_FULL_RENEW", 
    "SHIELD_FULL_RENEW_COUNTER", 
    "SHIELD_FULL_RENEW_END", 
    "SHIELD_HUGE_SIZES", 
    "SHIELD_LOSE", 
    "SHIELD_LOSE_COUNTER", 
    "SHIELD_LOSE_END", 
    "SHIELD_LOSE_STEP", 
    "SHIELD_LOSE_STEP_COUNTER", 
    "SHIELD_LOSE_STEP_END", 
    "SHIELD_NOT_VISIBLE_STATES", 
    "SHIELD_PART_BOTTOM", 
    "SHIELD_PART_LEFT", 
    "SHIELD_PART_RIGHT", 
    "SHIELD_PART_TOP", 
    "SHIELD_RENEW", 
    "SHIELD_RENEW_COUNTER", 
    "SHIELD_RENEW_END", 
    "SHIELD_RENEW_STATES", 
    "SOUND_AWARD_DIVISION", 
    "SOUND_AWARD_LEAGUE", 
    "SOUND_AWARD_QUALIFICATION", 
    "SOUND_AWARD_QUALIFICATION_STOP", 
    "SOUND_AWARD_RANK", 
    "SOUND_DIVISION_RECEIVE", 
    "SOUND_LEAGUE_DECREASE", 
    "SOUND_LEAGUE_INCREASE", 
    "SOUND_LEAGUE_RECEIVE", 
    "SOUND_RANK_FIRST_RECEIVE", 
    "SOUND_RANK_LAST_RECEIVE", 
    "SOUND_RANK_LOST", 
    "SOUND_RANK_LOST_POST_BATTLE", 
    "SOUND_RANK_NOTHING_POST_BATTLE", 
    "SOUND_RANK_REACHIVE", 
    "SOUND_RANK_REACHIVE_POST_BATTLE", 
    "SOUND_RANK_RECEIVE", 
    "SOUND_SEASON_COMPLETE_SHOW_AWARD", 
    "SOUND_SEASON_COMPLETE_SHOW_BTN", 
    "SOUND_SEASON_COMPLETE_SHOW_DIVISION", 
    "SOUND_SEASON_COMPLETE_SHOW_LEAGUE", 
    "SOUND_SEASON_COMPLETE_SHOW_RIBBON", 
    "SOUND_SHIELD_FULL_RENEW", 
    "SOUND_SHIELD_FULL_RENEW_POST_BATTLE", 
    "SOUND_SHIELD_LOSE", 
    "SOUND_SHIELD_LOSE_POST_BATTLE", 
    "SOUND_SHIELD_LOSE_STEP", 
    "SOUND_SHIELD_LOSE_STEP_POST_BATTLE", 
    "SOUND_SHIELD_RENEW", 
    "SOUND_SHIELD_RENEW_POST_BATTLE", 
    "SOUND_STEP_BONUS_POST_BATTLE", 
    "SOUND_STEP_BONUS_SHORT_POST_BATTLE", 
    "SOUND_STEP_LOST", 
    "SOUND_STEP_LOST_POST_BATTLE", 
    "SOUND_STEP_LOST_SHORT", 
    "SOUND_STEP_LOST_SHORT_POST_BATTLE", 
    "SOUND_STEP_RECEIVE", 
    "SOUND_STEP_RECEIVE_POST_BATTLE", 
    "SOUND_STEP_RECEIVE_SHORT", 
    "SOUND_STEP_RECEIVE_SHORT_POST_BATTLE", 
    "SOUND_WIDGET_OVER", 
    "STANDOFF_DOT", 
    "STANDOFF_INVISIBLE", 
    "STANDOFF_MINUS", 
    "STANDOFF_MINUS_BLIND", 
    "STANDOFF_PLUS", 
    "STANDOFF_PLUS_2", 
    "STANDOFF_RPOTECTED", 
    "STEP_JUST_LOST_SHORT_STATE", 
    "STEP_JUST_LOST_STATE", 
    "STEP_JUST_RECEIVED_BONUS_STATE", 
    "STEP_JUST_RECEIVED_SHORT_BONUS_STATE", 
    "STEP_JUST_RECEIVED_SHORT_STATE", 
    "STEP_JUST_RECEIVED_STATE", 
    "STEP_LOST_BLINK_STATE", 
    "STEP_NOT_ANIMATED_STATES", 
    "STEP_NOT_RECEIVED_STATE", 
    "STEP_NOT_RECEIVED_STATES", 
    "STEP_RECEIVED_BLINK_BONUS_STATE", 
    "STEP_RECEIVED_BLINK_STATE", 
    "STEP_RECEIVED_BONUS_STATE", 
    "STEP_RECEIVED_POSITIVE_STATE", 
    "STEP_RECEIVED_STATE", 
    "STEP_RECEIVED_STATES", 
    "STEP_VALUE_EARN", 
    "STEP_VALUE_LOSE", 
    "STEP_VALUE_NO_CHANGE", 
    "SUBTASK_STATE_DIVISION", 
    "SUBTASK_STATE_LEAGUE", 
    "SUBTASK_STATE_RANK", 
    "SUBTASK_STATE_RANK_LOST", 
    "SUBTASK_STATE_STAGE", 
    "VEH_RANK_RECEIVE_STATE", 
    "WIDGET_BIG", 
    "WIDGET_HUGE", 
    "WIDGET_MEDIUM", 
    "WIDGET_SIZES", 
    "WIDGET_SMALL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, User Interface, Hangar and Garage

### gui.shared.event_dispatcher.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.event_dispatcher.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.REQ_CRITERIA"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.event_dispatcher.RefillShells

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_RefillShells__price", 
    "_RefillShells__shells", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_buyContent", 
    "_buyNotRequiredAccept", 
    "_exchangeComplete", 
    "_finalize", 
    "_initialize", 
    "_mainContent", 
    "_onInventoryResync", 
    "_onLoading", 
    "_stateToContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange"
  ]
}

**Additional Topics:** Ballistics and Shells, Events and Handlers, User Interface

### gui.shared.event_dispatcher.RefillShells._buyNotRequiredAccept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.RefillShells"
}

**Additional Topics:** Ballistics and Shells, Events and Handlers, User Interface

### gui.shared.event_dispatcher.RefillShells._exchangeComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.RefillShells"
}

**Additional Topics:** Ballistics and Shells, Events and Handlers, User Interface

### gui.shared.event_dispatcher.RefillShells._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.RefillShells"
}

**Additional Topics:** Ballistics and Shells, Events and Handlers, User Interface

### gui.shared.event_dispatcher.RefillShells._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.RefillShells"
}

**Additional Topics:** Ballistics and Shells, Events and Handlers, User Interface

### gui.shared.event_dispatcher.RefillShells._onInventoryResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.RefillShells"
}

**Additional Topics:** Ballistics and Shells, Client-Server Communication, Events and Handlers, User Interface

### gui.shared.event_dispatcher.RefillShells._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.RefillShells"
}

**Additional Topics:** Ballistics and Shells, Events and Handlers, User Interface

### gui.shared.event_dispatcher.RefillShells._stateToContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.RefillShells"
}

**Additional Topics:** Ballistics and Shells, Events and Handlers, User Interface

### gui.shared.event_dispatcher.RefillShells.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.event_dispatcher.RefillShells"
}

**Additional Topics:** User Interface, Ballistics and Shells, Battle Modes and Scenarios, Events and Handlers

### gui.shared.event_dispatcher.RentType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLES_RENT", 
    "NO_RENT", 
    "SEASON_CYCLE_RENT", 
    "SEASON_RENT", 
    "TELECOM_RENT", 
    "TIME_RENT", 
    "WINS_RENT", 
    "WOTPLUS_RENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.SellModuleMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getActionVO", 
    "getActualPrices", 
    "getDefaultPrices", 
    "getDefaultValue", 
    "getMaxAvailableItemsCount", 
    "submit"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.SellModuleMeta.getActionVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.SellModuleMeta"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.SellModuleMeta.getActualPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.SellModuleMeta"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.SellModuleMeta.getDefaultPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.SellModuleMeta"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.SellModuleMeta.getDefaultValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.SellModuleMeta"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.SellModuleMeta.getMaxAvailableItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.SellModuleMeta"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.SellModuleMeta.submit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.SellModuleMeta"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.SettingsTabIndex

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "AIM", 
    "CONTROL", 
    "FEEDBACK", 
    "GAME", 
    "GRAPHICS", 
    "MARKERS", 
    "SOUND"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### gui.shared.event_dispatcher.URLMacros

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_URLMacros__MACROS_PREFIX", 
    "_getUserMacrosName", 
    "_replace", 
    "clear", 
    "hasMarcos", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.URLMacros._getUserMacrosName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, macros)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.URLMacros"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.URLMacros._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.URLMacros"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.URLMacros.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.URLMacros"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.URLMacros.hasMarcos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.URLMacros"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.URLMacros.parse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.event_dispatcher.URLMacros"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.VIEW_ALIAS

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

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.ViewKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher._purchaseOffer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases, Events and Handlers, User Interface

### gui.shared.event_dispatcher.closeViewsWithFlags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ignoreViews, viewFlags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.getBuyCollectibleVehiclesUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.event_dispatcher.getPlayerSeniorityAwardsUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.getSettingsWindowAlias

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration, XML and Game Configuration

### gui.shared.event_dispatcher.getShopURL

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.shared.event_dispatcher.isPopupsWindowsOpenDisabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Platform and System Integration

### gui.shared.event_dispatcher.mayObtainForMoney

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.notifyBattleResultsPosted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Battle Logic, User Interface

### gui.shared.event_dispatcher.parseIntCompactDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.pointcutable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pointcutTag=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.selectVehicleInHangar

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Vehicles

### gui.shared.event_dispatcher.shouldRedirectToSteamInfoPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.showAchievementEditView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### gui.shared.event_dispatcher.showAdvancedAchievementsView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (closeCallback=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### gui.shared.event_dispatcher.showAmmunitionSetupView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (**kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.showAnimatedDogTags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (initBackgroundId=0, initEngravingId=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.showAttachmentsSetPreview

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.showAwardWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.showBadgeInvoiceAwardWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Sound and Audio, Events and Handlers

### gui.shared.event_dispatcher.showBadges

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (backViewName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.showBattleAbilitiesConfirmDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Events and Handlers

### gui.shared.event_dispatcher.showBattlePassHowToEarnPointsView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (chapterID=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Events and Handlers

### gui.shared.event_dispatcher.showBattlePassVehicleAwardWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Events and Handlers, Vehicles

### gui.shared.event_dispatcher.showBlueprintsExchangeOverlay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url=, parent=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.showBonusDelayedConfirmationDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Timers and Scheduling

### gui.shared.event_dispatcher.showBubbleTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.showBuyBattlePassOverlay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### gui.shared.event_dispatcher.showBuyModuleDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.showChallengesAwardsWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.showClanInvitesWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Clans and Team Play, Events and Handlers, Social Features and Communication

### gui.shared.event_dispatcher.showClanProfileWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (clanDbID, clanAbbrev)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Clans and Team Play, Events and Handlers

### gui.shared.event_dispatcher.showClanQuestWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Clans and Team Play, Events and Handlers, Missions and Objectives

### gui.shared.event_dispatcher.showClanSearchWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Clans and Team Play, Events and Handlers

### gui.shared.event_dispatcher.showCollectionItemPreviewWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.event_dispatcher.showCollectionsIntro

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.showCollector20RewardWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### gui.shared.event_dispatcher.showCompareAmmunitionSelectorView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (**kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.showConfigurableVehiclePreview

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage, Resources and Configuration

### gui.shared.event_dispatcher.showCongrats

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (context)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.showCrewAboutView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (navigateFrom=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Crew and Skills, Events and Handlers

### gui.shared.event_dispatcher.showDeconstructionDeviceDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.showDeconstructionDeviceWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.showDeconstructionMultDeviceDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.showDelayedReward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Timers and Scheduling

### gui.shared.event_dispatcher.showDestroyPairModificationsDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Damage and Destruction, Events and Handlers

### gui.shared.event_dispatcher.showDogTagCustomizationConfirmDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Events and Handlers, Hangar and Garage

### gui.shared.event_dispatcher.showExchangeCurrencyWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### gui.shared.event_dispatcher.showExchangeCurrencyWindowModal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (**ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### gui.shared.event_dispatcher.showExchangeFreeXPWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.showExchangeGoldWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.showExchangeToApplyEasyTankEquipDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Vehicles

### gui.shared.event_dispatcher.showExchangeXPWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (needXP=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.shared.event_dispatcher.showLegacyBattleResultsWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Events and Handlers

### gui.shared.event_dispatcher.showLootBoxBuyWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.showMapboxAward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (numBattles, rewards)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.showMapboxPrimeTimeWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.showMapboxSurvey

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.showMarathonRewardScreen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (marathonPrefix)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### gui.shared.event_dispatcher.showMentorAssignment

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (**kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.showMissionAwardWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (award)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Missions and Objectives

### gui.shared.event_dispatcher.showMissionHubIntroWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Missions and Objectives

### gui.shared.event_dispatcher.showMultiAwardWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.showOfferGiftDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Store and Purchases

### gui.shared.event_dispatcher.showOfferGiftsWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Store and Purchases

### gui.shared.event_dispatcher.showOnboardingView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.showOptionalDeviceDemount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.shared.event_dispatcher.showOptionalDeviceDemountFromSlot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.shared.event_dispatcher.showOptionalDeviceDestroy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.shared.event_dispatcher.showPM30IntroWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (force=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.showPM30OperationAssemblingVideoWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Missions and Objectives

### gui.shared.event_dispatcher.showPersonalMissionCampaignSelectorWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.shared.event_dispatcher.showPersonalMissionChain

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Events and Handlers, User Interface

### gui.shared.event_dispatcher.showPersonalMissionsQuestAwardScreen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, User Interface

### gui.shared.event_dispatcher.showPetEventView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.showPetStorageView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.showPlatoonInfoDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.showPostProgressionPairModDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### gui.shared.event_dispatcher.showPrebattleHintsWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Events and Handlers

### gui.shared.event_dispatcher.showProfileWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.showProgressionRequiredStyleUnlockedWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Events and Handlers, Progression and Economy

### gui.shared.event_dispatcher.showProgressiveItemsRewardWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### gui.shared.event_dispatcher.showProgressiveRewardAwardWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### gui.shared.event_dispatcher.showRankedAwardWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers

### gui.shared.event_dispatcher.showRankedBattleIntro

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Events and Handlers, User Interface

### gui.shared.event_dispatcher.showRankedYearAwardWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers

### gui.shared.event_dispatcher.showRankedYearLBAwardWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Events and Handlers

### gui.shared.event_dispatcher.showSeniorityAwards

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.showSeniorityRewardVehiclesWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy, Vehicles

### gui.shared.event_dispatcher.showSeniorityVehicleSelectionFlow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.event_dispatcher.showServiceRecordWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (**kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.showShop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.shared.event_dispatcher.showSkillSelectWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Crew and Skills, Events and Handlers

### gui.shared.event_dispatcher.showSteamAddEmailOverlay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.showStorage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defaultSection=for_sell, tabId=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.showStorageBoosterInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (boosterID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.showStylePreview

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Events and Handlers

### gui.shared.event_dispatcher.showStyleProgressionPreview

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehCD, style, descr, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Events and Handlers, Progression and Economy

### gui.shared.event_dispatcher.showSubscriptionsPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.showTankSetupConfirmDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Vehicles

### gui.shared.event_dispatcher.showTankSetupExitConfirmDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Vehicles

### gui.shared.event_dispatcher.showTankwomanRecruitAwardDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Vehicles

### gui.shared.event_dispatcher.showTelecomRentDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.showTrophiesView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (closeCallback, parentScreen, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.showVanityRarityAwardScreen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (element)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.shared.event_dispatcher.showVehPostProgressionCmpView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### gui.shared.event_dispatcher.showVehPostProgressionView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### gui.shared.event_dispatcher.showVehicleHubModules

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.event_dispatcher.showVehiclePreviewWithoutBottomPanel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.event_dispatcher.showVehicleRentDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (intCD, rentType, nums, seasonType, price, buyParams)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Vehicles

### gui.shared.event_dispatcher.showVehicleStats

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.shared.event_dispatcher.showVehiclesSidebarDialogWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.event_dispatcher.showWinbackSelectRewardView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (selectableBonusTokens=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### gui.shared.event_dispatcher.showWithoutAwardListOperationIntroWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Missions and Objectives

### gui.shared.event_dispatcher.showWotPlusProductPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Store and Purchases

### gui.shared.event_dispatcher.waitShowOverlay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.shared.event_dispatcher.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

## Relationships

- gui.shared.event_dispatcher.ISeniorityAwardsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ISeniorityAwardsController.config (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- gui.shared.event_dispatcher.ISeniorityAwardsController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- gui.shared.event_dispatcher.IntroKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.shared.event_dispatcher.IntroKeys - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IntroKeys._member_type_ (Runtime class dictionary)
- gui.shared.event_dispatcher.QUESTS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IAppLoader.changeSpace (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IAppLoader.createBattle (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IAppLoader.attachCursor (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IAppLoader.fini (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IAppLoader.createLobby (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IAppLoader.detachCursor (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IAppLoader.showLobby (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IAppLoader.syncCursor (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IAppLoader.init (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IAppLoader.getApp (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IAppLoader.handleKey (Runtime class dictionary)
- gui.shared.event_dispatcher.IAppLoader - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.shared.event_dispatcher - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.shared.event_dispatcher - **IMPORTS** -> adisp (Runtime module namespace reference)
- gui.shared.event_dispatcher.IPetSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.IPetSystemController.storageProxy (Runtime property descriptor)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.IPetSystemController.petProxy (Runtime property descriptor)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.IPetSystemController.commandSender (Runtime property descriptor)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IPetSystemController.getStateBehavior (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IPetSystemController.getActiveEvent (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IPetSystemController.sendFirstClick (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.IPetSystemController.isEnabled (Runtime property descriptor)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IPetSystemController.addPetDev (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IPetSystemController.onStorageExited (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IPetSystemController.onStorageEntered (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IPetSystemController.getPetsConfig (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IPetSystemController.getAvailableNames (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IPetSystemController.showEventView (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IPetSystemController.buyPet (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IPetSystemController.getBonusConfig (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.IPetSystemController.requester (Runtime property descriptor)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IPetSystemController.getActivePet (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.IPetSystemController.petInHangar (Runtime property descriptor)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IPetSystemController.selectPetName (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IPetSystemController.addSynergyDev (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IPetSystemController.selectActivePet (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IPetSystemController.changePet (Runtime class dictionary)
- gui.shared.event_dispatcher.IPetSystemController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.IPetSystemController.isInStorage (Runtime property descriptor)
- gui.shared.event_dispatcher.AccountSettingsHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.AccountSettingsHelper - **DECLARES_METHOD** -> gui.shared.event_dispatcher.AccountSettingsHelper.welcomeScreenShown (Runtime class dictionary)
- gui.shared.event_dispatcher.AccountSettingsHelper - **DECLARES_METHOD** -> gui.shared.event_dispatcher.AccountSettingsHelper.isWelcomeScreenShown (Runtime class dictionary)
- gui.shared.event_dispatcher.PM_BRANCH - **INHERITS** -> potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.shared.event_dispatcher - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.shared.event_dispatcher.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.shared.event_dispatcher.LobbyWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.shared.event_dispatcher.LobbyWindow - **DECLARES_METHOD** -> gui.shared.event_dispatcher.LobbyWindow._getParent (Runtime class dictionary)
- gui.shared.event_dispatcher.LobbyWindow - **DECLARES_METHOD** -> gui.shared.event_dispatcher.LobbyWindow._LobbyWindow__loadedWindowPredicate (Runtime class dictionary)
- gui.shared.event_dispatcher.LobbyWindow - **DECLARES_METHOD** -> gui.shared.event_dispatcher.LobbyWindow.getInstances (Runtime class dictionary)
- gui.shared.event_dispatcher.IReferralProgramController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.event_dispatcher.IReferralProgramController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.IReferralProgramController.isNewReferralSeason (Runtime property descriptor)
- gui.shared.event_dispatcher.IReferralProgramController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.IReferralProgramController.isEnabled (Runtime property descriptor)
- gui.shared.event_dispatcher.IReferralProgramController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IReferralProgramController.getBubbleCount (Runtime class dictionary)
- gui.shared.event_dispatcher.IReferralProgramController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IReferralProgramController.updateBubble (Runtime class dictionary)
- gui.shared.event_dispatcher.IReferralProgramController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IReferralProgramController.isFirstIndication (Runtime class dictionary)
- gui.shared.event_dispatcher.IReferralProgramController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IReferralProgramController.setReferralHardDisabled (Runtime class dictionary)
- gui.shared.event_dispatcher.MAPBOX_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.CLANS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.IClanNotificationController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.event_dispatcher.IClanNotificationController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IClanNotificationController.getCounters (Runtime class dictionary)
- gui.shared.event_dispatcher.IClanNotificationController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IClanNotificationController.setCounters (Runtime class dictionary)
- gui.shared.event_dispatcher.IClanNotificationController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IClanNotificationController.resetCounters (Runtime class dictionary)
- gui.shared.event_dispatcher.RentType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.shared.event_dispatcher.REQ_CRITERIA - **DECLARES_METHOD** -> gui.shared.event_dispatcher.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.shared.event_dispatcher.RefillShells - **INHERITS** -> gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange (Runtime class __bases__)
- gui.shared.event_dispatcher.RefillShells - **DECLARES_METHOD** -> gui.shared.event_dispatcher.RefillShells._stateToContent (Runtime class dictionary)
- gui.shared.event_dispatcher.RefillShells - **DECLARES_METHOD** -> gui.shared.event_dispatcher.RefillShells._finalize (Runtime class dictionary)
- gui.shared.event_dispatcher.RefillShells - **DECLARES_METHOD** -> gui.shared.event_dispatcher.RefillShells._onLoading (Runtime class dictionary)
- gui.shared.event_dispatcher.RefillShells - **DECLARES_METHOD** -> gui.shared.event_dispatcher.RefillShells._initialize (Runtime class dictionary)
- gui.shared.event_dispatcher.RefillShells - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.RefillShells.viewModel (Runtime property descriptor)
- gui.shared.event_dispatcher.RefillShells - **DECLARES_METHOD** -> gui.shared.event_dispatcher.RefillShells._buyNotRequiredAccept (Runtime class dictionary)
- gui.shared.event_dispatcher.RefillShells - **DECLARES_METHOD** -> gui.shared.event_dispatcher.RefillShells._exchangeComplete (Runtime class dictionary)
- gui.shared.event_dispatcher.RefillShells - **DECLARES_METHOD** -> gui.shared.event_dispatcher.RefillShells._onInventoryResync (Runtime class dictionary)
- gui.shared.event_dispatcher.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.URLMacros - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.URLMacros - **DECLARES_METHOD** -> gui.shared.event_dispatcher.URLMacros.parse (Runtime class dictionary)
- gui.shared.event_dispatcher.URLMacros - **DECLARES_METHOD** -> gui.shared.event_dispatcher.URLMacros.clear (Runtime class dictionary)
- gui.shared.event_dispatcher.URLMacros - **DECLARES_METHOD** -> gui.shared.event_dispatcher.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.shared.event_dispatcher.URLMacros - **DECLARES_METHOD** -> gui.shared.event_dispatcher.URLMacros.hasMarcos (Runtime class dictionary)
- gui.shared.event_dispatcher.URLMacros - **DECLARES_METHOD** -> gui.shared.event_dispatcher.URLMacros._replace (Runtime class dictionary)
- gui.shared.event_dispatcher.RANKEDBATTLES_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.CongratsWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- gui.shared.event_dispatcher.DisplayFlags - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.shared.event_dispatcher.DisplayFlags - **DECLARES_METHOD** -> gui.shared.event_dispatcher.DisplayFlags._member_type_ (Runtime class dictionary)
- gui.shared.event_dispatcher.SettingsTabIndex - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.ExitFromShellsConfirm - **INHERITS** -> gui.impl.lobby.tank_setup.dialogs.refill_shells.RefillShells (Runtime class __bases__)
- gui.shared.event_dispatcher.ExitFromShellsConfirm - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ExitFromShellsConfirm._onLoading (Runtime class dictionary)
- gui.shared.event_dispatcher.ExitFromShellsConfirm - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ExitFromShellsConfirm._onCancelClicked (Runtime class dictionary)
- gui.shared.event_dispatcher.ExitFromShellsConfirm - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ExitFromShellsConfirm._getAdditionalData (Runtime class dictionary)
- gui.shared.event_dispatcher.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.event_dispatcher.IBoostersController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.event_dispatcher.IBoostersController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBoostersController.isGameModeSupported (Runtime class dictionary)
- gui.shared.event_dispatcher.IBoostersController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBoostersController.getExpirableBoosters (Runtime class dictionary)
- gui.shared.event_dispatcher.IBoostersController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBoostersController.shouldShowOnBoardingCardHint (Runtime class dictionary)
- gui.shared.event_dispatcher.IBoostersController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBoostersController.setCardHintSeenFor (Runtime class dictionary)
- gui.shared.event_dispatcher.IBoostersController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBoostersController.selectRandomBattle (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.event_dispatcher.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ICollectionsSystemController.getCollectionIDs (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ICollectionsSystemController.getNewCollectionItemCount (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ICollectionsSystemController.getCollectionItem (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ICollectionsSystemController.isItemReceived (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ICollectionsSystemController.getCollection (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ICollectionsSystemController.getLinkedCollections (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ICollectionsSystemController.getMaxProgressItemCount (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ICollectionsSystemController.getCollectionByName (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ICollectionsSystemController.getNewLinkedCollectionsItemCount (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ICollectionsSystemController.isRelatedEventActive (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ICollectionsSystemController.isEnabled (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ICollectionsSystemController.cache (Runtime property descriptor)
- gui.shared.event_dispatcher.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ICollectionsSystemController.isRewardReceived (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ICollectionsSystemController.isCollectionCompleted (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ICollectionsSystemController.getMaxItemCount (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ICollectionsSystemController.getReceivedItemCount (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ICollectionsSystemController.getCollections (Runtime class dictionary)
- gui.shared.event_dispatcher.ICollectionsSystemController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ICollectionsSystemController.getReceivedProgressItemCount (Runtime class dictionary)
- gui.shared.event_dispatcher.HeroTankPreviewAppearance - **INHERITS** -> CurrentVehicle.PreviewAppearance (Runtime class __bases__)
- gui.shared.event_dispatcher.HeroTankPreviewAppearance - **DECLARES_METHOD** -> gui.shared.event_dispatcher.HeroTankPreviewAppearance.refreshVehicle (Runtime class dictionary)
- gui.shared.event_dispatcher.HeroTankPreviewAppearance - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.HeroTankPreviewAppearance.vehicleEntityID (Runtime property descriptor)
- gui.shared.event_dispatcher - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.shared.event_dispatcher - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.shared.event_dispatcher.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.shared.event_dispatcher.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.shared.event_dispatcher.BoosterActivator - **INHERITS** -> gui.shared.gui_items.processors.goodies.BoosterProcessor (Runtime class __bases__)
- gui.shared.event_dispatcher.BoosterActivator - **DECLARES_METHOD** -> gui.shared.event_dispatcher.BoosterActivator._successHandler (Runtime class dictionary)
- gui.shared.event_dispatcher.BoosterActivator - **DECLARES_METHOD** -> gui.shared.event_dispatcher.BoosterActivator._request (Runtime class dictionary)
- gui.shared.event_dispatcher.BoosterActivator - **DECLARES_METHOD** -> gui.shared.event_dispatcher.BoosterActivator._getMsgCtx (Runtime class dictionary)
- gui.shared.event_dispatcher.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.event_dispatcher.SellModuleMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta (Runtime class __bases__)
- gui.shared.event_dispatcher.SellModuleMeta - **DECLARES_METHOD** -> gui.shared.event_dispatcher.SellModuleMeta.getDefaultPrices (Runtime class dictionary)
- gui.shared.event_dispatcher.SellModuleMeta - **DECLARES_METHOD** -> gui.shared.event_dispatcher.SellModuleMeta.submit (Runtime class dictionary)
- gui.shared.event_dispatcher.SellModuleMeta - **DECLARES_METHOD** -> gui.shared.event_dispatcher.SellModuleMeta.getMaxAvailableItemsCount (Runtime class dictionary)
- gui.shared.event_dispatcher.SellModuleMeta - **DECLARES_METHOD** -> gui.shared.event_dispatcher.SellModuleMeta.getActualPrices (Runtime class dictionary)
- gui.shared.event_dispatcher.SellModuleMeta - **DECLARES_METHOD** -> gui.shared.event_dispatcher.SellModuleMeta.getActionVO (Runtime class dictionary)
- gui.shared.event_dispatcher.SellModuleMeta - **DECLARES_METHOD** -> gui.shared.event_dispatcher.SellModuleMeta.getDefaultValue (Runtime class dictionary)
- gui.shared.event_dispatcher.I18nConfirmDialogMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.I18nDialogMeta (Runtime class __bases__)
- gui.shared.event_dispatcher.GameSeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.event_dispatcher.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.Money - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.Money.gold (Runtime property descriptor)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money.getShortage (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money.replace (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money._setValue (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money.apply (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.Money.eventCoin (Runtime property descriptor)
- gui.shared.event_dispatcher.Money - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.Money.equipCoin (Runtime property descriptor)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money.iterallitems (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money.getNegative (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money.hasMoney (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money.get (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.Money.bpcoin (Runtime property descriptor)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money.replaceAll (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money.iteritems (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money.copy (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.Money.crystal (Runtime property descriptor)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money.getPositive (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money.toAbs (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money.getCurrency (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money.isDefined (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money.makeMoney (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money.isCompound (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money._Money__convert (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money.isSet (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.Money.currencies (Runtime property descriptor)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money.exchange (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money.makeFrom (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money._copy (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money.toNonNegative (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money.toDictsList (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money.toSignDict (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.Money.credits (Runtime property descriptor)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money.items (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money.toDict (Runtime class dictionary)
- gui.shared.event_dispatcher.Money - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Money.getSignValue (Runtime class dictionary)
- gui.shared.event_dispatcher.LobbyNotificationWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- gui.shared.event_dispatcher.LobbyNotificationWindow - **DECLARES_METHOD** -> gui.shared.event_dispatcher.LobbyNotificationWindow.load (Runtime class dictionary)
- gui.shared.event_dispatcher.LobbyNotificationWindow - **DECLARES_METHOD** -> gui.shared.event_dispatcher.LobbyNotificationWindow._getParent (Runtime class dictionary)
- gui.shared.event_dispatcher.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.event_dispatcher.GuiImplViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.shared.event_dispatcher.GuiImplViewLoadParams - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.GuiImplViewLoadParams.viewClass (Runtime property descriptor)
- gui.shared.event_dispatcher.GuiImplViewLoadParams - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.GuiImplViewLoadParams.uiImpl (Runtime property descriptor)
- gui.shared.event_dispatcher.GuiImplViewLoadParams - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.GuiImplViewLoadParams.scope (Runtime property descriptor)
- gui.shared.event_dispatcher - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.shared.event_dispatcher.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.IGuiLoader.scale (Runtime property descriptor)
- gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.IGuiLoader.formatters (Runtime property descriptor)
- gui.shared.event_dispatcher.IGuiLoader - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IGuiLoader.fini (Runtime class dictionary)
- gui.shared.event_dispatcher.IGuiLoader - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IGuiLoader.init (Runtime class dictionary)
- gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.IGuiLoader.tutorial (Runtime property descriptor)
- gui.shared.event_dispatcher.DIALOG_BUTTON_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.isPaused (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getState (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.isActive (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.isBought (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.isVisible (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.shared.event_dispatcher.IBattlePassController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.shared.event_dispatcher.NotificationEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.NotificationEvent - **DECLARES_METHOD** -> gui.shared.event_dispatcher.NotificationEvent.isEventSet (Runtime class dictionary)
- gui.shared.event_dispatcher.BrowserLobbyTopState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.shared.event_dispatcher.BrowserLobbyTopState - **DECLARES_METHOD** -> gui.shared.event_dispatcher.BrowserLobbyTopState.goTo (Runtime class dictionary)
- gui.shared.event_dispatcher.BrowserLobbyTopState - **DECLARES_METHOD** -> gui.shared.event_dispatcher.BrowserLobbyTopState.serializeParams (Runtime class dictionary)
- gui.shared.event_dispatcher.BrowserLobbyTopState - **DECLARES_METHOD** -> gui.shared.event_dispatcher.BrowserLobbyTopState._getViewLoadCtx (Runtime class dictionary)
- gui.shared.event_dispatcher.BrowserLobbyTopState - **DECLARES_METHOD** -> gui.shared.event_dispatcher.BrowserLobbyTopState._PARENT_CLS (Runtime class dictionary)
- gui.shared.event_dispatcher.BrowserLobbyTopState - **DECLARES_METHOD** -> gui.shared.event_dispatcher.BrowserLobbyTopState._onEntered (Runtime class dictionary)
- gui.shared.event_dispatcher - **EXPOSES_RUNTIME_INSTANCE** -> gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- gui.shared.event_dispatcher.IBrowserController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.event_dispatcher.IBrowserController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBrowserController.load (Runtime class dictionary)
- gui.shared.event_dispatcher.IBrowserController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBrowserController.getAllBrowsers (Runtime class dictionary)
- gui.shared.event_dispatcher.IBrowserController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBrowserController.removeFilterHandler (Runtime class dictionary)
- gui.shared.event_dispatcher.IBrowserController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBrowserController.addFilterHandler (Runtime class dictionary)
- gui.shared.event_dispatcher.IBrowserController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBrowserController.getBrowser (Runtime class dictionary)
- gui.shared.event_dispatcher.IBrowserController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IBrowserController.delBrowser (Runtime class dictionary)
- gui.shared.event_dispatcher.STORAGE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.WindowStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.event_dispatcher.EPICBATTLES_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.shared.event_dispatcher.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IGoodiesCache.fini (Runtime class dictionary)
- gui.shared.event_dispatcher.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.shared.event_dispatcher.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IGoodiesCache.clear (Runtime class dictionary)
- gui.shared.event_dispatcher.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.shared.event_dispatcher.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.shared.event_dispatcher.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.shared.event_dispatcher.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.shared.event_dispatcher.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.shared.event_dispatcher.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IGoodiesCache.init (Runtime class dictionary)
- gui.shared.event_dispatcher.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.shared.event_dispatcher.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.shared.event_dispatcher.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.shared.event_dispatcher.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.shared.event_dispatcher.IGoodiesCache - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.shared.event_dispatcher.BOOSTER_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.event_dispatcher.WindowNotificationCommand - **INHERITS** -> gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> gui.shared.event_dispatcher.WindowNotificationCommand.execute (Runtime class dictionary)
- gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> gui.shared.event_dispatcher.WindowNotificationCommand.init (Runtime class dictionary)
- gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> gui.shared.event_dispatcher.WindowNotificationCommand.fini (Runtime class dictionary)
- gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> gui.shared.event_dispatcher.WindowNotificationCommand.getWindow (Runtime class dictionary)
- gui.shared.event_dispatcher.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.event_dispatcher.ViewFlags - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ViewFlags.getViewType (Runtime class dictionary)
- gui.shared.event_dispatcher - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.event_dispatcher - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.shared.event_dispatcher.TankSetupConfirmDialog - **INHERITS** -> gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange (Runtime class __bases__)
- gui.shared.event_dispatcher.TankSetupConfirmDialog - **DECLARES_METHOD** -> gui.shared.event_dispatcher.TankSetupConfirmDialog._finalize (Runtime class dictionary)
- gui.shared.event_dispatcher.TankSetupConfirmDialog - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.TankSetupConfirmDialog.viewModel (Runtime property descriptor)
- gui.shared.event_dispatcher.TankSetupConfirmDialog - **DECLARES_METHOD** -> gui.shared.event_dispatcher.TankSetupConfirmDialog._buyNotRequiredAccept (Runtime class dictionary)
- gui.shared.event_dispatcher.TankSetupConfirmDialog - **DECLARES_METHOD** -> gui.shared.event_dispatcher.TankSetupConfirmDialog._exchangeComplete (Runtime class dictionary)
- gui.shared.event_dispatcher.TankSetupConfirmDialog - **DECLARES_METHOD** -> gui.shared.event_dispatcher.TankSetupConfirmDialog._onInventoryResync (Runtime class dictionary)
- gui.shared.event_dispatcher.TankSetupConfirmDialog - **DECLARES_METHOD** -> gui.shared.event_dispatcher.TankSetupConfirmDialog._stateToContent (Runtime class dictionary)
- gui.shared.event_dispatcher.TankSetupConfirmDialog - **DECLARES_METHOD** -> gui.shared.event_dispatcher.TankSetupConfirmDialog._onLoading (Runtime class dictionary)
- gui.shared.event_dispatcher.TankSetupConfirmDialog - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.TankSetupConfirmDialog.items (Runtime property descriptor)
- gui.shared.event_dispatcher.TankSetupConfirmDialog - **DECLARES_METHOD** -> gui.shared.event_dispatcher.TankSetupConfirmDialog._initialize (Runtime class dictionary)
- gui.shared.event_dispatcher.TankSetupConfirmDialog - **DECLARES_METHOD** -> gui.shared.event_dispatcher.TankSetupConfirmDialog._transitToExchange (Runtime class dictionary)
- gui.shared.event_dispatcher.EventNotificationCommand - **INHERITS** -> gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- gui.shared.event_dispatcher.EventNotificationCommand - **DECLARES_METHOD** -> gui.shared.event_dispatcher.EventNotificationCommand.execute (Runtime class dictionary)
- gui.shared.event_dispatcher.EventNotificationCommand - **DECLARES_METHOD** -> gui.shared.event_dispatcher.EventNotificationCommand.init (Runtime class dictionary)
- gui.shared.event_dispatcher.EventNotificationCommand - **DECLARES_METHOD** -> gui.shared.event_dispatcher.EventNotificationCommand.getEvent (Runtime class dictionary)
- gui.shared.event_dispatcher.EventNotificationCommand - **DECLARES_METHOD** -> gui.shared.event_dispatcher.EventNotificationCommand.fini (Runtime class dictionary)
- gui.shared.event_dispatcher.EventNotificationCommand - **DECLARES_METHOD** -> gui.shared.event_dispatcher.EventNotificationCommand.getWindow (Runtime class dictionary)
- gui.shared.event_dispatcher.SFWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.shared.event_dispatcher.SFWindow - **DECLARES_METHOD** -> gui.shared.event_dispatcher.SFWindow.load (Runtime class dictionary)
- gui.shared.event_dispatcher.SFWindow - **DECLARES_METHOD** -> gui.shared.event_dispatcher.SFWindow._finalize (Runtime class dictionary)
- gui.shared.event_dispatcher.SFWindow - **DECLARES_METHOD** -> gui.shared.event_dispatcher.SFWindow._SFWindow__onViewDispose (Runtime class dictionary)
- gui.shared.event_dispatcher.SFWindow - **DECLARES_METHOD** -> gui.shared.event_dispatcher.SFWindow.setContent (Runtime class dictionary)
- gui.shared.event_dispatcher.SFWindow - **DECLARES_METHOD** -> gui.shared.event_dispatcher.SFWindow.wait (Runtime class dictionary)
- gui.shared.event_dispatcher.SFWindow - **DECLARES_METHOD** -> gui.shared.event_dispatcher.SFWindow.setViewLoaded (Runtime class dictionary)
- gui.shared.event_dispatcher.SFWindow - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.SFWindow.loadParams (Runtime property descriptor)
- gui.shared.event_dispatcher.SFWindow - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.SFWindow.showingStatus (Runtime property descriptor)
- gui.shared.event_dispatcher.SFWindow - **DECLARES_METHOD** -> gui.shared.event_dispatcher.SFWindow.getName (Runtime class dictionary)
- gui.shared.event_dispatcher.SFWindow - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.SFWindow.content (Runtime property descriptor)
- gui.shared.event_dispatcher.SFWindow - **DECLARES_METHOD** -> gui.shared.event_dispatcher.SFWindow.isParamsEqual (Runtime class dictionary)
- gui.shared.event_dispatcher.SFWindow - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.SFWindow.windowStatus (Runtime property descriptor)
- gui.shared.event_dispatcher.I18nInfoDialogMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.I18nDialogMeta (Runtime class __bases__)
- gui.shared.event_dispatcher.GuiSettingsBehavior - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.event_dispatcher.Window - **INHERITS** -> frameworks.wulf.py_object_binder.PyObjectEntity (Runtime class __bases__)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window.load (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window._cFocusChanged (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.Window.layer (Runtime property descriptor)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window._cInit (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.Window.uniqueID (Runtime property descriptor)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window._Window__attachToDecorator (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window.show (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window._Window__onDecoratorStatusChanged (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window.tryFocus (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.Window.typeFlag (Runtime property descriptor)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window._cFini (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window._onReady (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window._swapShowingStates (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window._getDecoratorViewModel (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.Window.showingStatus (Runtime property descriptor)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window._cPositionChanged (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window.setParent (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window.resetLayer (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window._onContentReady (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window._cReady (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window._onHidden (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.Window.windowFlags (Runtime property descriptor)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window._Window__detachFromDecorator (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.Window.content (Runtime property descriptor)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window._Window__detachFromContent (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.Window.isReady (Runtime property descriptor)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window._onShown (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window.destroy (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.Window.size (Runtime property descriptor)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window.isHidden (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window._onContentReleased (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window._Window__onContentStatusChanged (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window._cResized (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window._finalize (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window._onDecoratorReady (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.Window.parent (Runtime property descriptor)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window._onFocus (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window._Window__attachToContent (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window._onDecoratorReleased (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window.hide (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window.canBeClosed (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window.checkWindowFlags (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.Window.decorator (Runtime property descriptor)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window.setContent (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window._cWindowStatusChanged (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.Window.globalPosition (Runtime property descriptor)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window.setDecorator (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window.isModal (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window._initialize (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window.setLayer (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window.reload (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.Window.isFocused (Runtime property descriptor)
- gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.Window.stateFlag (Runtime property descriptor)
- gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.Window.modalityFlag (Runtime property descriptor)
- gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.Window.position (Runtime property descriptor)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window.getName (Runtime class dictionary)
- gui.shared.event_dispatcher.Window - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.Window.windowStatus (Runtime property descriptor)
- gui.shared.event_dispatcher.Window - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Window._cShowingStatusChanged (Runtime class dictionary)
- gui.shared.event_dispatcher.PERSONAL_MISSIONS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.event_dispatcher.Currency - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.event_dispatcher.Currency - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.event_dispatcher.Currency - **DECLARES_METHOD** -> gui.shared.event_dispatcher.Currency.convertExternal (Runtime class dictionary)
- gui.shared.event_dispatcher.CTRL_ENTITY_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.attrgetter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.TankSetupExitConfirmDialog - **INHERITS** -> gui.impl.lobby.tank_setup.dialogs.confirm_dialog.TankSetupConfirmDialog (Runtime class __bases__)
- gui.shared.event_dispatcher.TankSetupExitConfirmDialog - **DECLARES_METHOD** -> gui.shared.event_dispatcher.TankSetupExitConfirmDialog._onInventoryResync (Runtime class dictionary)
- gui.shared.event_dispatcher.TankSetupExitConfirmDialog - **DECLARES_METHOD** -> gui.shared.event_dispatcher.TankSetupExitConfirmDialog._onLoading (Runtime class dictionary)
- gui.shared.event_dispatcher.TankSetupExitConfirmDialog - **DECLARES_METHOD** -> gui.shared.event_dispatcher.TankSetupExitConfirmDialog._TankSetupExitConfirmDialog__isChangedInInventory (Runtime class dictionary)
- gui.shared.event_dispatcher.TankSetupExitConfirmDialog - **DECLARES_METHOD** -> gui.shared.event_dispatcher.TankSetupExitConfirmDialog._TankSetupExitConfirmDialog__isNeedToCheckCount (Runtime class dictionary)
- gui.shared.event_dispatcher.TankSetupExitConfirmDialog - **DECLARES_METHOD** -> gui.shared.event_dispatcher.TankSetupExitConfirmDialog._onCancelClicked (Runtime class dictionary)
- gui.shared.event_dispatcher.TankSetupExitConfirmDialog - **DECLARES_METHOD** -> gui.shared.event_dispatcher.TankSetupExitConfirmDialog._getAdditionalData (Runtime class dictionary)
- gui.shared.event_dispatcher - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)
- gui.shared.event_dispatcher.INotificationWindowController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.INotificationWindowController.releasePostponed (Runtime class dictionary)
- gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.INotificationWindowController.lock (Runtime class dictionary)
- gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.INotificationWindowController.clear (Runtime class dictionary)
- gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.INotificationWindowController.isExecuting (Runtime class dictionary)
- gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.INotificationWindowController.hasLock (Runtime class dictionary)
- gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.INotificationWindowController.unlock (Runtime class dictionary)
- gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.INotificationWindowController.append (Runtime class dictionary)
- gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.INotificationWindowController.postponedCount (Runtime property descriptor)
- gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.INotificationWindowController.isEnabled (Runtime class dictionary)
- gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.INotificationWindowController.postponeActive (Runtime class dictionary)
- gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.INotificationWindowController.hasWindow (Runtime class dictionary)
- gui.shared.event_dispatcher.ILimitedUIController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.event_dispatcher.ILimitedUIController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ILimitedUIController.isInited (Runtime property descriptor)
- gui.shared.event_dispatcher.ILimitedUIController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.shared.event_dispatcher.ILimitedUIController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.shared.event_dispatcher.ILimitedUIController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.shared.event_dispatcher.ILimitedUIController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.shared.event_dispatcher.ILimitedUIController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.shared.event_dispatcher.ILimitedUIController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.shared.event_dispatcher.ILimitedUIController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.shared.event_dispatcher.ILimitedUIController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ILimitedUIController.version (Runtime property descriptor)
- gui.shared.event_dispatcher.ILimitedUIController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.shared.event_dispatcher.ILimitedUIController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.shared.event_dispatcher.ILimitedUIController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.shared.event_dispatcher.ILimitedUIController - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.shared.event_dispatcher.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.event_dispatcher.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.event_dispatcher.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.IItemsCache.items (Runtime property descriptor)
- gui.shared.event_dispatcher.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.event_dispatcher.IItemsCache - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IItemsCache.update (Runtime class dictionary)
- gui.shared.event_dispatcher.IItemsCache - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IItemsCache.fini (Runtime class dictionary)
- gui.shared.event_dispatcher.IItemsCache - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IItemsCache.init (Runtime class dictionary)
- gui.shared.event_dispatcher.IItemsCache - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.event_dispatcher.IMarathonEventsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.event_dispatcher.IMarathonEventsController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IMarathonEventsController.getMarathons (Runtime class dictionary)
- gui.shared.event_dispatcher.IMarathonEventsController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IMarathonEventsController.addMarathon (Runtime class dictionary)
- gui.shared.event_dispatcher.IMarathonEventsController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IMarathonEventsController.getTokensData (Runtime class dictionary)
- gui.shared.event_dispatcher.IMarathonEventsController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IMarathonEventsController.isAnyActive (Runtime class dictionary)
- gui.shared.event_dispatcher.IMarathonEventsController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IMarathonEventsController.getFirstEnabledMarathon (Runtime class dictionary)
- gui.shared.event_dispatcher.IMarathonEventsController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IMarathonEventsController.doesShowAnyMissionsTab (Runtime class dictionary)
- gui.shared.event_dispatcher.IMarathonEventsController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IMarathonEventsController.getMarathon (Runtime class dictionary)
- gui.shared.event_dispatcher.IMarathonEventsController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IMarathonEventsController.delMarathon (Runtime class dictionary)
- gui.shared.event_dispatcher.IMarathonEventsController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IMarathonEventsController.getPrefix (Runtime class dictionary)
- gui.shared.event_dispatcher.IMarathonEventsController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IMarathonEventsController.getPrimaryMarathon (Runtime class dictionary)
- gui.shared.event_dispatcher.IMarathonEventsController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IMarathonEventsController.getVisibleInPostBattleQuests (Runtime class dictionary)
- gui.shared.event_dispatcher.IMarathonEventsController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IMarathonEventsController.getQuestsData (Runtime class dictionary)
- gui.shared.event_dispatcher.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.shared.event_dispatcher.IHeroTankController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.event_dispatcher.IHeroTankController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IHeroTankController.getCurrentFromBoxes (Runtime class dictionary)
- gui.shared.event_dispatcher.IHeroTankController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IHeroTankController.getCurrentRelatedURL (Runtime class dictionary)
- gui.shared.event_dispatcher.IHeroTankController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IHeroTankController.getCurrentTankStyleId (Runtime class dictionary)
- gui.shared.event_dispatcher.IHeroTankController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IHeroTankController.getRandomTankCD (Runtime class dictionary)
- gui.shared.event_dispatcher.IHeroTankController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IHeroTankController.isEnabled (Runtime class dictionary)
- gui.shared.event_dispatcher.IHeroTankController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IHeroTankController.getCurrentShopUrl (Runtime class dictionary)
- gui.shared.event_dispatcher.IHeroTankController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IHeroTankController.setDebugTankCD (Runtime class dictionary)
- gui.shared.event_dispatcher.IHeroTankController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IHeroTankController.setEnabled (Runtime class dictionary)
- gui.shared.event_dispatcher.IHeroTankController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IHeroTankController.getCurrentVehicleName (Runtime class dictionary)
- gui.shared.event_dispatcher.IHeroTankController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IHeroTankController.getCurrentTankCrew (Runtime class dictionary)
- gui.shared.event_dispatcher.IHeroTankController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IHeroTankController.setInteractive (Runtime class dictionary)
- gui.shared.event_dispatcher.IHeroTankController - **DECLARES_METHOD** -> gui.shared.event_dispatcher.IHeroTankController.getCurrentTankCD (Runtime class dictionary)
- gui.shared.event_dispatcher.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.event_dispatcher - **IMPORTS** -> Steam (Runtime module namespace reference)
- gui.shared.event_dispatcher - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- gui.shared.event_dispatcher.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.shared.event_dispatcher.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.shared.event_dispatcher.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.update (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.event_dispatcher.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.event_dispatcher.ILobbyContext - **DECLARES_METHOD** -> gui.shared.event_dispatcher.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)