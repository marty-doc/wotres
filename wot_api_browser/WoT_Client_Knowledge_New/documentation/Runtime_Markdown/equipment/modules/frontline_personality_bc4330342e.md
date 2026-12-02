# frontline_personality

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frontline_personality
- **Objects:** 262
- **Updated:** 2026-12-02 10:59:19

## Objects

### frontline_personality

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline_personality.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "ACCOUNT_DEFAULT_SETTINGS", 
    "ARENA_BONUS_TYPE", 
    "ARENA_GUI_TYPE", 
    "AbstractBattleMode", 
    "AccountSettings", 
    "BATTLE_EXT_PACKAGES", 
    "CTRL_MODE_NAME", 
    "CTRL_TYPE", 
    "ClientFrontlineBattleMode", 
    "ClientFrontlineTrainingBattleMode", 
    "EPICBATTLES_ALIASES", 
    "FLLookAtKillerMode", 
    "FrontlineEventBanner", 
    "HAS_DEV_RESOURCES", 
    "KEY_SETTINGS", 
    "LOBBY_EXT_PACKAGES", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "ViewAlias", 
    "absolute_import", 
    "extendIntroByType", 
    "fini", 
    "g_overrideScaleFormViewsConfig", 
    "gui_constants", 
    "init", 
    "initFLLimitedUIIDs", 
    "initHangarGuiConsts", 
    "isEpicBattlesEntryPointAvailable", 
    "preInit", 
    "registerFLBattleRepositories", 
    "registerFLEquipmentController", 
    "registerFLEquipmentsItems", 
    "registerFLPrebattles", 
    "registerFLScaleform", 
    "registerQuestFlags", 
    "start"
  ]
}

### frontline_personality.ARENA_BONUS_TYPE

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

**Additional Topics:** Battle Logic

### frontline_personality.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic

### frontline_personality.AbstractBattleMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 185, 
  "attribute_names": [
    "_ARENA_BONUS_TYPE", 
    "_ARENA_GUI_TYPE", 
    "_BASE_CHAT_LOG_FLAGS", 
    "_BASE_QUEUE_CONTROLLER_CLASS", 
    "_BASE_WINNER_PROCESSOR_CLASS", 
    "_BATTLE_MGR_NAME", 
    "_BATTLE_RESULTS_CONFIG", 
    "_CLIENT_BANNER_ENTRY_POINT_ALIAS", 
    "_CLIENT_BATTLE_PAGE", 
    "_CLIENT_GAME_SEASON_TYPE", 
    "_CLIENT_PRB_ACTION_NAME", 
    "_CLIENT_PRB_ACTION_NAME_SQUAD", 
    "_CLIENT_REPLAY_MODE_TAG", 
    "_CLIENT_SETTINGS_VIEW_ALIAS", 
    "_CLIENT_SM_TYPES", 
    "_FAIRPLAY_VEHICLE_BATTLE_STATS_COMPONENT", 
    "_FORBIDDEN_VEHICLE_TAGS", 
    "_GAME_PARAMS_KEY", 
    "_INVITATION_TYPE", 
    "_NEW_VEHICLES_TAGS", 
    "_PREBATTLE_TYPE", 
    "_QUEUE_TYPE", 
    "_REQUIRED_VEHICLE_TAGS", 
    "_ROSTER_TYPE", 
    "_SEASON_MANAGER_TYPE", 
    "_SEASON_TYPE", 
    "_SEASON_TYPE_BY_NAME", 
    "_SM_TYPES", 
    "_SM_TYPE_AUTO_MAINTENANCE", 
    "_SM_TYPE_BATTLE_RESULT", 
    "_UNIT_MGR_FLAGS", 
    "_UNIT_MGR_NAME", 
    "_VSE_BATTLE_RESULTS_PARSER", 
    "_battleMgrConfig", 
    "_client_DynamicObjectCacheClass", 
    "_client_LobbyContextMenuOptions", 
    "_client_advancedChatComponent", 
    "_client_ammunitionPanelViews", 
    "_client_ammunitionSetupViews", 
    "_client_arenaDescrClass", 
    "_client_arenaInfoKeys", 
    "_client_attackReasonToCode", 
    "_client_awardControllerHandlers", 
    "_client_bannerEntryPointLUIRule", 
    "_client_bannerEntryPointValidatorMethod", 
    "_client_battleChannelController", 
    "_client_battleControllersRepository", 
    "_client_battleEntry", 
    "_client_battleRequiredLibraries", 
    "_client_battleResultStatsCtrlClass", 
    "_client_battleResultsEntryState", 
    "_client_battleResultsReusables", 
    "_client_bonusTokens", 
    "_client_canSelectPrbEntity", 
    "_client_controlModes", 
    "_client_customizationHangarDisabled", 
    "_client_displayedClassTagGetter", 
    "_client_dynamicViewsForMonitoring", 
    "_client_equipmentItems", 
    "_client_equipmentItemsTooltipMovies", 
    "_client_equipmentTriggers", 
    "_client_gameControllers", 
    "_client_gfNotifications", 
    "_client_guiItemsCacheInvalidators", 
    "_client_hangarDynamicGuiProvider", 
    "_client_hangarEventBannerType", 
    "_client_hangarPresetsReader", 
    "_client_limitedUITokensInfos", 
    "_client_lobbyRequiredLibraries", 
    "_client_lootBoxAutoOpenSubFormatters", 
    "_client_lowPriorityWulfWindows", 
    "_client_messengerClientFormatters", 
    "_client_messengerServerFormatters", 
    "_client_modeHiddenVehiclesCriteria", 
    "_client_modeSelectorItemsClass", 
    "_client_notificationActionHandlers", 
    "_client_platoonLayouts", 
    "_client_platoonSearchViewClass", 
    "_client_platoonViewClass", 
    "_client_platoonWelcomeViewClass", 
    "_client_prbEntityClass", 
    "_client_prbEntryPointClass", 
    "_client_prbSquadEntityClass", 
    "_client_prbSquadEntryPointClass", 
    "_client_prebattleCtrlMode", 
    "_client_providerBattleQueue", 
    "_client_readyVehicleCheckers", 
    "_client_seasonControllerHandler", 
    "_client_selectorColumn", 
    "_client_selectorItemsCreator", 
    "_client_selectorSquadItemsCreator", 
    "_client_sharedControllersRepository", 
    "_client_squadFinderClass", 
    "_client_tokenQuestsSubFormatters", 
    "_client_unitMembersOrderKey", 
    "_client_userMissionPlugins", 
    "_client_vehicleViewStates", 
    "_client_viewsForMonitoring", 
    "_rosterClass", 
    "_server_canCreateUnitMgr", 
    "_server_invitationSquadExtraHandler", 
    "_server_unitAssemblerImpl", 
    "_server_unitAssemblerImplToChecker", 
    "_server_unitAssemblerImplToQueue", 
    "_server_unitChecker", 
    "_server_unitCmdHandlers", 
    "_server_unitConnector", 
    "_server_unitMethodRoles", 
    "registerAmmunitionPanelViews", 
    "registerAmmunitionSetupViews", 
    "registerAttackReasonToCode", 
    "registerAutoMaintenanceSysMsgType", 
    "registerBannerEntryPointLUIRule", 
    "registerBannerEntryPointValidatorMethod", 
    "registerBase", 
    "registerBaseSeasonManager", 
    "registerBaseSeasonType", 
    "registerBaseUnit", 
    "registerBattleChannelController", 
    "registerBattleControllersRepository", 
    "registerBattleEntry", 
    "registerBattleResultSysMsgType", 
    "registerBattleResultsConfig", 
    "registerBattleResultsEntryState", 
    "registerCell", 
    "registerClient", 
    "registerClientAdvancedChatComponent", 
    "registerClientArenaInfoKeys", 
    "registerClientAwardControllerHandlers", 
    "registerClientBattleResultReusabled", 
    "registerClientBattleResultsCtrl", 
    "registerClientBonusTokens", 
    "registerClientDynamicViewsForMonitoring", 
    "registerClientEquipmentItems", 
    "registerClientEquipmentTriggers", 
    "registerClientGamefaceNotifications", 
    "registerClientHangarPresets", 
    "registerClientLootBoxAutoOpenSubFormatters", 
    "registerClientNotificationHandlers", 
    "registerClientPlatoon", 
    "registerClientReplay", 
    "registerClientSeasonType", 
    "registerClientSelector", 
    "registerClientSquadFinder", 
    "registerClientSquadSelector", 
    "registerClientSystemMessagesTypes", 
    "registerClientTokenQuestsSubFormatters", 
    "registerClientUserMissionPlugins", 
    "registerClientVehicleTags", 
    "registerClientViewsForMonitoring", 
    "registerCommon", 
    "registerControlModes", 
    "registerCustomizationHangarDecorator", 
    "registerDevReplayMode", 
    "registerDisplayedClassTagGetter", 
    "registerDynamicObjectCache", 
    "registerFairplayVehicleBattleStats", 
    "registerGameControllers", 
    "registerGuiItemsCacheInvalidators", 
    "registerGuiType", 
    "registerHangarEventBanner", 
    "registerLimitedUITokens", 
    "registerLobbyContextMenuOptions", 
    "registerLowPriorityWulfWindows", 
    "registerMessengerClientFormatters", 
    "registerMessengerServerFormatters", 
    "registerNonReplayMode", 
    "registerPrbTypeForWotPlusAssistant", 
    "registerPrebattleCtrlMode", 
    "registerProviderBattleQueue", 
    "registerQueueCtrlMatchmakerStatsName", 
    "registerScaleformRequiredLibraries", 
    "registerSettingsWindow", 
    "registerSharedControllersRepository", 
    "registerSquadTypes", 
    "registerSystemMessagesTypes", 
    "registerVehicleTags", 
    "registerVehicleViewStates", 
    "registerVseBattleResultsParser", 
    "registerWinnerProcessor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### frontline_personality.AbstractBattleMode._battleMgrConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Resources and Configuration

### frontline_personality.AbstractBattleMode._client_DynamicObjectCacheClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_LobbyContextMenuOptions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Localization and Text

### frontline_personality.AbstractBattleMode._client_advancedChatComponent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### frontline_personality.AbstractBattleMode._client_ammunitionPanelViews

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_ammunitionSetupViews

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### frontline_personality.AbstractBattleMode._client_arenaDescrClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_arenaInfoKeys

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_attackReasonToCode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_awardControllerHandlers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### frontline_personality.AbstractBattleMode._client_bannerEntryPointLUIRule

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_bannerEntryPointValidatorMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_battleChannelController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### frontline_personality.AbstractBattleMode._client_battleControllersRepository

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### frontline_personality.AbstractBattleMode._client_battleEntry

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_battleRequiredLibraries

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_battleResultStatsCtrlClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_battleResultsEntryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_battleResultsReusables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_bonusTokens

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_canSelectPrbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, BigWorld Engine, Client-Server Communication, Entities and Components

### frontline_personality.AbstractBattleMode._client_controlModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_customizationHangarDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Hangar and Garage, Battle Logic, Client-Server Communication, Vehicle Customization

### frontline_personality.AbstractBattleMode._client_displayedClassTagGetter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_dynamicViewsForMonitoring

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### frontline_personality.AbstractBattleMode._client_equipmentItems

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_equipmentItemsTooltipMovies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_equipmentTriggers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_gameControllers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### frontline_personality.AbstractBattleMode._client_gfNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Social Features and Communication

### frontline_personality.AbstractBattleMode._client_guiItemsCacheInvalidators

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_hangarDynamicGuiProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Hangar and Garage

### frontline_personality.AbstractBattleMode._client_hangarEventBannerType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Events and Handlers

### frontline_personality.AbstractBattleMode._client_hangarPresetsReader

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Hangar and Garage

### frontline_personality.AbstractBattleMode._client_limitedUITokensInfos

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_lobbyRequiredLibraries

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_lootBoxAutoOpenSubFormatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_lowPriorityWulfWindows

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### frontline_personality.AbstractBattleMode._client_messengerClientFormatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Social Features and Communication

### frontline_personality.AbstractBattleMode._client_messengerServerFormatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Battle Logic, Social Features and Communication

### frontline_personality.AbstractBattleMode._client_modeHiddenVehiclesCriteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Vehicles

### frontline_personality.AbstractBattleMode._client_modeSelectorItemsClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_notificationActionHandlers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Events and Handlers

### frontline_personality.AbstractBattleMode._client_platoonLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_platoonSearchViewClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### frontline_personality.AbstractBattleMode._client_platoonViewClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### frontline_personality.AbstractBattleMode._client_platoonWelcomeViewClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### frontline_personality.AbstractBattleMode._client_prbEntityClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, BigWorld Engine, Client-Server Communication, Entities and Components

### frontline_personality.AbstractBattleMode._client_prbEntryPointClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_prbSquadEntityClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, BigWorld Engine, Client-Server Communication, Entities and Components

### frontline_personality.AbstractBattleMode._client_prbSquadEntryPointClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_prebattleCtrlMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_providerBattleQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Matchmaker and Matchmaking

### frontline_personality.AbstractBattleMode._client_readyVehicleCheckers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Vehicles

### frontline_personality.AbstractBattleMode._client_seasonControllerHandler

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### frontline_personality.AbstractBattleMode._client_selectorColumn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_selectorItemsCreator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_selectorSquadItemsCreator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_sharedControllersRepository

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### frontline_personality.AbstractBattleMode._client_squadFinderClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_tokenQuestsSubFormatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Missions and Objectives

### frontline_personality.AbstractBattleMode._client_unitMembersOrderKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._client_userMissionPlugins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Missions and Objectives

### frontline_personality.AbstractBattleMode._client_vehicleViewStates

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### frontline_personality.AbstractBattleMode._client_viewsForMonitoring

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### frontline_personality.AbstractBattleMode._rosterClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Matchmaker and Matchmaking

### frontline_personality.AbstractBattleMode._server_canCreateUnitMgr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._server_invitationSquadExtraHandler

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Events and Handlers

### frontline_personality.AbstractBattleMode._server_unitAssemblerImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._server_unitAssemblerImplToChecker

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._server_unitAssemblerImplToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Matchmaker and Matchmaking

### frontline_personality.AbstractBattleMode._server_unitChecker

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._server_unitCmdHandlers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Events and Handlers

### frontline_personality.AbstractBattleMode._server_unitConnector

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode._server_unitMethodRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode.registerAmmunitionPanelViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Battle Logic

### frontline_personality.AbstractBattleMode.registerAmmunitionSetupViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, User Interface

### frontline_personality.AbstractBattleMode.registerAttackReasonToCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### frontline_personality.AbstractBattleMode.registerAutoMaintenanceSysMsgType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### frontline_personality.AbstractBattleMode.registerBannerEntryPointLUIRule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### frontline_personality.AbstractBattleMode.registerBannerEntryPointValidatorMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### frontline_personality.AbstractBattleMode.registerBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### frontline_personality.AbstractBattleMode.registerBaseSeasonManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### frontline_personality.AbstractBattleMode.registerBaseSeasonType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extConstants)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### frontline_personality.AbstractBattleMode.registerBaseUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### frontline_personality.AbstractBattleMode.registerBattleChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components

### frontline_personality.AbstractBattleMode.registerBattleControllersRepository

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### frontline_personality.AbstractBattleMode.registerBattleEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### frontline_personality.AbstractBattleMode.registerBattleResultSysMsgType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### frontline_personality.AbstractBattleMode.registerBattleResultsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Resources and Configuration

### frontline_personality.AbstractBattleMode.registerBattleResultsEntryState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### frontline_personality.AbstractBattleMode.registerCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### frontline_personality.AbstractBattleMode.registerClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode.registerClientAdvancedChatComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### frontline_personality.AbstractBattleMode.registerClientArenaInfoKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### frontline_personality.AbstractBattleMode.registerClientAwardControllerHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### frontline_personality.AbstractBattleMode.registerClientBattleResultReusabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode.registerClientBattleResultsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode.registerClientBonusTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode.registerClientDynamicViewsForMonitoring

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### frontline_personality.AbstractBattleMode.registerClientEquipmentItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode.registerClientEquipmentTriggers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode.registerClientGamefaceNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Social Features and Communication

### frontline_personality.AbstractBattleMode.registerClientHangarPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Hangar and Garage

### frontline_personality.AbstractBattleMode.registerClientLootBoxAutoOpenSubFormatters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode.registerClientNotificationHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Events and Handlers

### frontline_personality.AbstractBattleMode.registerClientPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode.registerClientReplay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Replays and Battle Recording

### frontline_personality.AbstractBattleMode.registerClientSeasonType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extConstants)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode.registerClientSelector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode.registerClientSquadFinder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode.registerClientSquadSelector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.AbstractBattleMode.registerClientSystemMessagesTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Platform and System Integration

### frontline_personality.AbstractBattleMode.registerClientTokenQuestsSubFormatters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Missions and Objectives

### frontline_personality.AbstractBattleMode.registerClientUserMissionPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Missions and Objectives

### frontline_personality.AbstractBattleMode.registerClientVehicleTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extConstants)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Vehicles

### frontline_personality.AbstractBattleMode.registerClientViewsForMonitoring

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### frontline_personality.AbstractBattleMode.registerCommon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### frontline_personality.AbstractBattleMode.registerControlModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### frontline_personality.AbstractBattleMode.registerCustomizationHangarDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Hangar and Garage, Battle Logic, Vehicle Customization

### frontline_personality.AbstractBattleMode.registerDevReplayMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Replays and Battle Recording

### frontline_personality.AbstractBattleMode.registerDisplayedClassTagGetter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### frontline_personality.AbstractBattleMode.registerDynamicObjectCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### frontline_personality.AbstractBattleMode.registerFairplayVehicleBattleStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Vehicles

### frontline_personality.AbstractBattleMode.registerGameControllers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components

### frontline_personality.AbstractBattleMode.registerGuiItemsCacheInvalidators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### frontline_personality.AbstractBattleMode.registerGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### frontline_personality.AbstractBattleMode.registerHangarEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Events and Handlers, Hangar and Garage

### frontline_personality.AbstractBattleMode.registerLimitedUITokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### frontline_personality.AbstractBattleMode.registerLobbyContextMenuOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Localization and Text

### frontline_personality.AbstractBattleMode.registerLowPriorityWulfWindows

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, User Interface, Platform and System Integration

### frontline_personality.AbstractBattleMode.registerMessengerClientFormatters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extGuiConstants)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Social Features and Communication

### frontline_personality.AbstractBattleMode.registerMessengerServerFormatters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Social Features and Communication

### frontline_personality.AbstractBattleMode.registerNonReplayMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Replays and Battle Recording

### frontline_personality.AbstractBattleMode.registerPrbTypeForWotPlusAssistant

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadoutType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### frontline_personality.AbstractBattleMode.registerPrebattleCtrlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### frontline_personality.AbstractBattleMode.registerProviderBattleQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Matchmaker and Matchmaking

### frontline_personality.AbstractBattleMode.registerQueueCtrlMatchmakerStatsName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matchmakerStatsSectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Matchmaker and Matchmaking, Battle Logic

### frontline_personality.AbstractBattleMode.registerScaleformRequiredLibraries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, User Interface

### frontline_personality.AbstractBattleMode.registerSettingsWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, User Interface, Resources and Configuration

### frontline_personality.AbstractBattleMode.registerSharedControllersRepository

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components

### frontline_personality.AbstractBattleMode.registerSquadTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### frontline_personality.AbstractBattleMode.registerSystemMessagesTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Platform and System Integration

### frontline_personality.AbstractBattleMode.registerVehicleTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Vehicles

### frontline_personality.AbstractBattleMode.registerVehicleViewStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, User Interface, Vehicles

### frontline_personality.AbstractBattleMode.registerVseBattleResultsParser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### frontline_personality.AbstractBattleMode.registerWinnerProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Platform and System Integration

### frontline_personality.AccountSettings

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

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### frontline_personality.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### frontline_personality.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### frontline_personality.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### frontline_personality.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, Security and Validation, XML and Game Configuration

### frontline_personality.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Controls and Input, Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Battle Logic, Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, XML and Game Configuration

### frontline_personality.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** User Interface, Resources and Configuration, Vehicles, XML and Game Configuration

### frontline_personality.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Resources and Configuration, XML and Game Configuration

### frontline_personality.CTRL_MODE_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### frontline_personality.CTRL_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DEVELOPMENT", 
    "OPTIONAL", 
    "USUAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline_personality.ClientFrontlineBattleMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_ARENA_BONUS_TYPE", 
    "_ARENA_GUI_TYPE", 
    "_CLIENT_BANNER_ENTRY_POINT_ALIAS", 
    "_CLIENT_BATTLE_PAGE", 
    "_CLIENT_PRB_ACTION_NAME", 
    "_PREBATTLE_TYPE", 
    "_QUEUE_TYPE", 
    "_client_ammunitionPanelViews", 
    "_client_ammunitionSetupViews", 
    "_client_bannerEntryPointLUIRule", 
    "_client_bannerEntryPointValidatorMethod", 
    "_client_battleRequiredLibraries", 
    "_client_controlModes", 
    "_client_hangarDynamicGuiProvider", 
    "_client_hangarEventBannerType", 
    "_client_hangarPresetsReader", 
    "_client_providerBattleQueue"
  ], 
  "bases": [
    "constants_utils.AbstractBattleMode"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.ClientFrontlineBattleMode._client_ammunitionPanelViews

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.ClientFrontlineBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Battle Logic, Client-Server Communication

### frontline_personality.ClientFrontlineBattleMode._client_ammunitionSetupViews

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.ClientFrontlineBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### frontline_personality.ClientFrontlineBattleMode._client_bannerEntryPointLUIRule

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.ClientFrontlineBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.ClientFrontlineBattleMode._client_bannerEntryPointValidatorMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.ClientFrontlineBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.ClientFrontlineBattleMode._client_battleRequiredLibraries

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.ClientFrontlineBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.ClientFrontlineBattleMode._client_controlModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.ClientFrontlineBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### frontline_personality.ClientFrontlineBattleMode._client_hangarDynamicGuiProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.ClientFrontlineBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Hangar and Garage

### frontline_personality.ClientFrontlineBattleMode._client_hangarEventBannerType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.ClientFrontlineBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Events and Handlers

### frontline_personality.ClientFrontlineBattleMode._client_hangarPresetsReader

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.ClientFrontlineBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Hangar and Garage

### frontline_personality.ClientFrontlineBattleMode._client_providerBattleQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.ClientFrontlineBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Matchmaker and Matchmaking

### frontline_personality.ClientFrontlineTrainingBattleMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_ARENA_BONUS_TYPE", 
    "_ARENA_GUI_TYPE", 
    "_CLIENT_BANNER_ENTRY_POINT_ALIAS", 
    "_CLIENT_PRB_ACTION_NAME", 
    "_PREBATTLE_TYPE"
  ], 
  "bases": [
    "frontline_personality.ClientFrontlineBattleMode"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### frontline_personality.EPICBATTLES_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "EPIC_BATTLES_ENTRY_POINT", 
    "EPIC_BATTLES_PRIME_TIME_ALIAS", 
    "EPIC_BATTLES_PROGRESS_INFO_ALIAS", 
    "EPIC_BATTLES_VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic

### frontline_personality.FLLookAtKillerMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_canSwitchToAllyVehicle"
  ], 
  "bases": [
    "AvatarInputHandler.kill_cam_modes.LookAtKillerMode"
  ]
}

**Additional Topics:** Battle Modes and Scenarios

### frontline_personality.FLLookAtKillerMode._canSwitchToAllyVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.FLLookAtKillerMode"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicles

### frontline_personality.FrontlineEventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "NAME", 
    "_FrontlineEventBanner__epicController", 
    "_FrontlineEventBanner__eventsService", 
    "_FrontlineEventBanner__onUpdate", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "eventEndDate", 
    "eventStartDate", 
    "hasRewards", 
    "isMode", 
    "onAppear", 
    "onAppearAnimationPlayed", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "timerValue"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

**Additional Topics:** Events and Handlers

### frontline_personality.FrontlineEventBanner._FrontlineEventBanner__onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.FrontlineEventBanner"
}

**Additional Topics:** Events and Handlers

### frontline_personality.FrontlineEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.FrontlineEventBanner"
}

**Additional Topics:** Events and Handlers

### frontline_personality.FrontlineEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.FrontlineEventBanner"
}

**Additional Topics:** Events and Handlers

### frontline_personality.FrontlineEventBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.FrontlineEventBanner"
}

**Additional Topics:** Events and Handlers

### frontline_personality.FrontlineEventBanner.eventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.FrontlineEventBanner"
}

**Additional Topics:** Events and Handlers

### frontline_personality.FrontlineEventBanner.eventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.FrontlineEventBanner"
}

**Additional Topics:** Events and Handlers

### frontline_personality.FrontlineEventBanner.hasRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.FrontlineEventBanner"
}

**Additional Topics:** Events and Handlers, Progression and Economy

### frontline_personality.FrontlineEventBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.FrontlineEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers

### frontline_personality.FrontlineEventBanner.onAppear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.FrontlineEventBanner"
}

**Additional Topics:** Events and Handlers

### frontline_personality.FrontlineEventBanner.onAppearAnimationPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.FrontlineEventBanner"
}

**Additional Topics:** Animation, Events and Handlers

### frontline_personality.FrontlineEventBanner.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.FrontlineEventBanner"
}

**Additional Topics:** Events and Handlers

### frontline_personality.FrontlineEventBanner.onDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.FrontlineEventBanner"
}

**Additional Topics:** Events and Handlers

### frontline_personality.FrontlineEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.FrontlineEventBanner"
}

**Additional Topics:** Events and Handlers

### frontline_personality.FrontlineEventBanner.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.FrontlineEventBanner"
}

**Additional Topics:** Events and Handlers

### frontline_personality.FrontlineEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline_personality.FrontlineEventBanner"
}

**Additional Topics:** Events and Handlers, Timers and Scheduling

### frontline_personality.HAS_DEV_RESOURCES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Resources and Configuration

### frontline_personality.KEY_SETTINGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

settings

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### frontline_personality.PREBATTLE_ACTION_NAME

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

**Additional Topics:** Battle Logic

### frontline_personality.PREBATTLE_TYPE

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

**Additional Topics:** Battle Logic

### frontline_personality.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Matchmaker and Matchmaking

### frontline_personality.ViewAlias

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** User Interface

### frontline_personality.ViewAlias._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline_personality.ViewAlias"
}

**Additional Topics:** User Interface

### frontline_personality.extendIntroByType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frontline_personality.fini

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frontline_personality.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frontline_personality.initFLLimitedUIIDs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frontline_personality.initHangarGuiConsts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiConstants, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Hangar and Garage

### frontline_personality.isEpicBattlesEntryPointAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### frontline_personality.preInit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frontline_personality.registerFLBattleRepositories

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### frontline_personality.registerFLEquipmentController

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components

### frontline_personality.registerFLEquipmentsItems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### frontline_personality.registerFLPrebattles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### frontline_personality.registerFLScaleform

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### frontline_personality.registerQuestFlags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### frontline_personality.start

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- frontline_personality - **IMPORTS** -> frontline.gui.gui_constants (Runtime module namespace reference)
- frontline_personality.FrontlineEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- frontline_personality.FrontlineEventBanner - **DECLARES_METHOD** -> frontline_personality.FrontlineEventBanner._FrontlineEventBanner__onUpdate (Runtime class dictionary)
- frontline_personality.FrontlineEventBanner - **DECLARES_METHOD** -> frontline_personality.FrontlineEventBanner.onClick (Runtime class dictionary)
- frontline_personality.FrontlineEventBanner - **DECLARES_PROPERTY** -> frontline_personality.FrontlineEventBanner.eventEndDate (Runtime property descriptor)
- frontline_personality.FrontlineEventBanner - **DECLARES_METHOD** -> frontline_personality.FrontlineEventBanner.onAppear (Runtime class dictionary)
- frontline_personality.FrontlineEventBanner - **DECLARES_METHOD** -> frontline_personality.FrontlineEventBanner.onAppearAnimationPlayed (Runtime class dictionary)
- frontline_personality.FrontlineEventBanner - **DECLARES_PROPERTY** -> frontline_personality.FrontlineEventBanner.isMode (Runtime property descriptor)
- frontline_personality.FrontlineEventBanner - **DECLARES_PROPERTY** -> frontline_personality.FrontlineEventBanner.borderColor (Runtime property descriptor)
- frontline_personality.FrontlineEventBanner - **DECLARES_PROPERTY** -> frontline_personality.FrontlineEventBanner.hasRewards (Runtime property descriptor)
- frontline_personality.FrontlineEventBanner - **DECLARES_PROPERTY** -> frontline_personality.FrontlineEventBanner.playAppearAnim (Runtime property descriptor)
- frontline_personality.FrontlineEventBanner - **DECLARES_PROPERTY** -> frontline_personality.FrontlineEventBanner.bannerState (Runtime property descriptor)
- frontline_personality.FrontlineEventBanner - **DECLARES_METHOD** -> frontline_personality.FrontlineEventBanner.createToolTipContent (Runtime class dictionary)
- frontline_personality.FrontlineEventBanner - **DECLARES_PROPERTY** -> frontline_personality.FrontlineEventBanner.timerValue (Runtime property descriptor)
- frontline_personality.FrontlineEventBanner - **DECLARES_METHOD** -> frontline_personality.FrontlineEventBanner.prepare (Runtime class dictionary)
- frontline_personality.FrontlineEventBanner - **DECLARES_PROPERTY** -> frontline_personality.FrontlineEventBanner.eventStartDate (Runtime property descriptor)
- frontline_personality.FrontlineEventBanner - **DECLARES_METHOD** -> frontline_personality.FrontlineEventBanner.onDisappear (Runtime class dictionary)
- frontline_personality.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline_personality.CTRL_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline_personality.AbstractBattleMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_modeSelectorItemsClass (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_platoonLayouts (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerMessengerServerFormatters (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerClientAdvancedChatComponent (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_battleEntry (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerBattleResultsConfig (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerClientViewsForMonitoring (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._server_invitationSquadExtraHandler (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerClient (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerVehicleViewStates (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_gfNotifications (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerProviderBattleQueue (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_customizationHangarDisabled (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerBattleEntry (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_sharedControllersRepository (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerDynamicObjectCache (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerClientTokenQuestsSubFormatters (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerSettingsWindow (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_prbEntityClass (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerCell (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerClientReplay (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_advancedChatComponent (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_battleChannelController (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_prebattleCtrlMode (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerGameControllers (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._rosterClass (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._server_unitAssemblerImpl (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerQueueCtrlMatchmakerStatsName (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_ammunitionSetupViews (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_bannerEntryPointLUIRule (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_hangarDynamicGuiProvider (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_controlModes (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerMessengerClientFormatters (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_dynamicViewsForMonitoring (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerScaleformRequiredLibraries (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerLimitedUITokens (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerClientLootBoxAutoOpenSubFormatters (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerClientSeasonType (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_selectorColumn (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerClientDynamicViewsForMonitoring (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerClientPlatoon (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._battleMgrConfig (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_LobbyContextMenuOptions (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_viewsForMonitoring (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_modeHiddenVehiclesCriteria (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_providerBattleQueue (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerBaseSeasonManager (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerGuiType (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerClientVehicleTags (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerVseBattleResultsParser (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_attackReasonToCode (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerLobbyContextMenuOptions (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerBattleResultSysMsgType (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_awardControllerHandlers (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerVehicleTags (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerWinnerProcessor (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerClientBattleResultReusabled (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerBattleResultsEntryState (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerClientEquipmentItems (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_notificationActionHandlers (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_platoonSearchViewClass (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._server_unitChecker (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerClientSquadFinder (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerBannerEntryPointValidatorMethod (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_bonusTokens (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_equipmentItemsTooltipMovies (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerClientAwardControllerHandlers (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_hangarPresetsReader (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerCommon (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_guiItemsCacheInvalidators (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_messengerClientFormatters (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._server_unitMethodRoles (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_battleResultsEntryState (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._server_unitCmdHandlers (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._server_unitAssemblerImplToQueue (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_prbEntryPointClass (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._server_unitConnector (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_lootBoxAutoOpenSubFormatters (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerPrbTypeForWotPlusAssistant (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerSquadTypes (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_battleControllersRepository (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_hangarEventBannerType (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerDisplayedClassTagGetter (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_limitedUITokensInfos (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerBattleChannelController (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_unitMembersOrderKey (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_ammunitionPanelViews (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_arenaDescrClass (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._server_unitAssemblerImplToChecker (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_gameControllers (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_lobbyRequiredLibraries (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_bannerEntryPointValidatorMethod (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_platoonViewClass (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_platoonWelcomeViewClass (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerNonReplayMode (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerBase (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_battleResultsReusables (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerClientNotificationHandlers (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_arenaInfoKeys (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerCustomizationHangarDecorator (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerClientUserMissionPlugins (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerBaseUnit (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerAmmunitionPanelViews (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_seasonControllerHandler (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerAmmunitionSetupViews (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_prbSquadEntryPointClass (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerClientSquadSelector (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_battleRequiredLibraries (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_userMissionPlugins (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_DynamicObjectCacheClass (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerClientGamefaceNotifications (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerHangarEventBanner (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_squadFinderClass (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerSharedControllersRepository (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerLowPriorityWulfWindows (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerGuiItemsCacheInvalidators (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerClientArenaInfoKeys (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerSystemMessagesTypes (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_selectorItemsCreator (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_prbSquadEntityClass (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_canSelectPrbEntity (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerClientSelector (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerBaseSeasonType (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_selectorSquadItemsCreator (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_equipmentItems (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerBannerEntryPointLUIRule (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_equipmentTriggers (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_readyVehicleCheckers (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerAutoMaintenanceSysMsgType (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_battleResultStatsCtrlClass (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerDevReplayMode (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_vehicleViewStates (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerClientBonusTokens (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerClientHangarPresets (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_lowPriorityWulfWindows (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_messengerServerFormatters (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerAttackReasonToCode (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._server_canCreateUnitMgr (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_displayedClassTagGetter (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerControlModes (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_PROPERTY** -> frontline_personality.AbstractBattleMode._client_tokenQuestsSubFormatters (Runtime property descriptor)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerBattleControllersRepository (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerFairplayVehicleBattleStats (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerClientSystemMessagesTypes (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerPrebattleCtrlMode (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerClientBattleResultsCtrl (Runtime class dictionary)
- frontline_personality.AbstractBattleMode - **DECLARES_METHOD** -> frontline_personality.AbstractBattleMode.registerClientEquipmentTriggers (Runtime class dictionary)
- frontline_personality.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline_personality.EPICBATTLES_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline_personality.ClientFrontlineBattleMode - **INHERITS** -> constants_utils.AbstractBattleMode (Runtime class __bases__)
- frontline_personality.ClientFrontlineBattleMode - **DECLARES_PROPERTY** -> frontline_personality.ClientFrontlineBattleMode._client_bannerEntryPointLUIRule (Runtime property descriptor)
- frontline_personality.ClientFrontlineBattleMode - **DECLARES_PROPERTY** -> frontline_personality.ClientFrontlineBattleMode._client_hangarDynamicGuiProvider (Runtime property descriptor)
- frontline_personality.ClientFrontlineBattleMode - **DECLARES_PROPERTY** -> frontline_personality.ClientFrontlineBattleMode._client_controlModes (Runtime property descriptor)
- frontline_personality.ClientFrontlineBattleMode - **DECLARES_PROPERTY** -> frontline_personality.ClientFrontlineBattleMode._client_bannerEntryPointValidatorMethod (Runtime property descriptor)
- frontline_personality.ClientFrontlineBattleMode - **DECLARES_PROPERTY** -> frontline_personality.ClientFrontlineBattleMode._client_hangarEventBannerType (Runtime property descriptor)
- frontline_personality.ClientFrontlineBattleMode - **DECLARES_PROPERTY** -> frontline_personality.ClientFrontlineBattleMode._client_ammunitionPanelViews (Runtime property descriptor)
- frontline_personality.ClientFrontlineBattleMode - **DECLARES_PROPERTY** -> frontline_personality.ClientFrontlineBattleMode._client_providerBattleQueue (Runtime property descriptor)
- frontline_personality.ClientFrontlineBattleMode - **DECLARES_PROPERTY** -> frontline_personality.ClientFrontlineBattleMode._client_hangarPresetsReader (Runtime property descriptor)
- frontline_personality.ClientFrontlineBattleMode - **DECLARES_PROPERTY** -> frontline_personality.ClientFrontlineBattleMode._client_battleRequiredLibraries (Runtime property descriptor)
- frontline_personality.ClientFrontlineBattleMode - **DECLARES_PROPERTY** -> frontline_personality.ClientFrontlineBattleMode._client_ammunitionSetupViews (Runtime property descriptor)
- frontline_personality.FLLookAtKillerMode - **INHERITS** -> AvatarInputHandler.kill_cam_modes.LookAtKillerMode (Runtime class __bases__)
- frontline_personality.FLLookAtKillerMode - **DECLARES_METHOD** -> frontline_personality.FLLookAtKillerMode._canSwitchToAllyVehicle (Runtime class dictionary)
- frontline_personality.ClientFrontlineTrainingBattleMode - **INHERITS** -> frontline_personality.ClientFrontlineBattleMode (Runtime class __bases__)
- frontline_personality.ViewAlias - **INHERITS** -> gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- frontline_personality.ViewAlias - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- frontline_personality.ViewAlias - **DECLARES_METHOD** -> frontline_personality.ViewAlias._const_type (Runtime class dictionary)
- frontline_personality.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.getNotifications (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.getFilterDefault (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.setManualData (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.getNotificationDefault (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.setUIFlag (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.getFilterDefaults (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings._getValue (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.completeVersionedRules (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.setCounters (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.getFavorites (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.clearCache (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.getCounters (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.setNotifications (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings._readSection (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.getNewbieHints (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.setNewbieHints (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings._readUserSection (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.isCleanPC (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.getBattleHints (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.getUIFlag (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.getFilter (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.setSettings (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.getSessionSettings (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.rebindKey (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.convert (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.getSettings (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.setFavorites (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.getSettingsDefault (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.setBattleHints (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.setFilter (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.getManualData (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings._setValue (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.onSettingsChanging (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.clearVersionedRules (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- frontline_personality.AccountSettings - **DECLARES_METHOD** -> frontline_personality.AccountSettings.setSessionSettings (Runtime class dictionary)