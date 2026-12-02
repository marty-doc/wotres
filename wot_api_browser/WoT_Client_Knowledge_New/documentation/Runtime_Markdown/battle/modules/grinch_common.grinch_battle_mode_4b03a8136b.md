# grinch_common.grinch_battle_mode

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/grinch_common.grinch_battle_mode
- **Objects:** 161
- **Updated:** 2026-12-02 11:00:33

## Objects

### grinch_common.grinch_battle_mode

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/common/grinch_common/grinch_battle_mode.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_GUI_TYPE", 
    "AbstractBattleMode", 
    "BATTLE_MODE_VEH_TAGS_EXCEPT_EVENT", 
    "Configs", 
    "GameSeasonType", 
    "GrinchBattleMode", 
    "INVITATION_TYPE", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "ROSTER_TYPE", 
    "UNIT_MGR_FLAGS", 
    "absolute_import", 
    "grinch"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_BONUS_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._battleMgrConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_DynamicObjectCacheClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_LobbyContextMenuOptions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Localization and Text

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_advancedChatComponent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_ammunitionPanelViews

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_ammunitionSetupViews

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_arenaDescrClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_arenaInfoKeys

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_attackReasonToCode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_awardControllerHandlers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_bannerEntryPointLUIRule

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_bannerEntryPointValidatorMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_battleChannelController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_battleControllersRepository

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_battleEntry

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_battleRequiredLibraries

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_battleResultStatsCtrlClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_battleResultsEntryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_battleResultsReusables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_bonusTokens

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_canSelectPrbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Client-Server Communication, Entities and Components

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_controlModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_customizationHangarDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Hangar and Garage, Client-Server Communication, Vehicle Customization

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_displayedClassTagGetter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_dynamicViewsForMonitoring

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_equipmentItems

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Client-Server Communication

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_equipmentItemsTooltipMovies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Client-Server Communication

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_equipmentTriggers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Client-Server Communication

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_gameControllers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_gfNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Social Features and Communication

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_guiItemsCacheInvalidators

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_hangarDynamicGuiProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_hangarEventBannerType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_hangarPresetsReader

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_limitedUITokensInfos

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_lobbyRequiredLibraries

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_lootBoxAutoOpenSubFormatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_lowPriorityWulfWindows

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_messengerClientFormatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Social Features and Communication

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_messengerServerFormatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Social Features and Communication

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_modeHiddenVehiclesCriteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Vehicles

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_modeSelectorItemsClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_notificationActionHandlers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_platoonLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_platoonSearchViewClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_platoonViewClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_platoonWelcomeViewClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_prbEntityClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Client-Server Communication, Entities and Components

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_prbEntryPointClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_prbSquadEntityClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Client-Server Communication, Entities and Components

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_prbSquadEntryPointClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_prebattleCtrlMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_providerBattleQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Matchmaker and Matchmaking

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_readyVehicleCheckers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Vehicles

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_seasonControllerHandler

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_selectorColumn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_selectorItemsCreator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_selectorSquadItemsCreator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_sharedControllersRepository

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_squadFinderClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_tokenQuestsSubFormatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_unitMembersOrderKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_userMissionPlugins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_vehicleViewStates

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### grinch_common.grinch_battle_mode.AbstractBattleMode._client_viewsForMonitoring

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### grinch_common.grinch_battle_mode.AbstractBattleMode._rosterClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### grinch_common.grinch_battle_mode.AbstractBattleMode._server_canCreateUnitMgr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._server_invitationSquadExtraHandler

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### grinch_common.grinch_battle_mode.AbstractBattleMode._server_unitAssemblerImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._server_unitAssemblerImplToChecker

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._server_unitAssemblerImplToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Matchmaker and Matchmaking

### grinch_common.grinch_battle_mode.AbstractBattleMode._server_unitChecker

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._server_unitCmdHandlers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### grinch_common.grinch_battle_mode.AbstractBattleMode._server_unitConnector

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode._server_unitMethodRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerAmmunitionPanelViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerAmmunitionSetupViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerAttackReasonToCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerAutoMaintenanceSysMsgType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerBannerEntryPointLUIRule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerBannerEntryPointValidatorMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerBaseSeasonManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerBaseSeasonType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extConstants)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerBaseUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerBattleChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerBattleControllersRepository

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerBattleEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerBattleResultSysMsgType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerBattleResultsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerBattleResultsEntryState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientAdvancedChatComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientArenaInfoKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientAwardControllerHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Entities and Components, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientBattleResultReusabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientBattleResultsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientBonusTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientDynamicViewsForMonitoring

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientEquipmentItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Client-Server Communication

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientEquipmentTriggers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Client-Server Communication

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientGamefaceNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Social Features and Communication

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientHangarPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientLootBoxAutoOpenSubFormatters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientNotificationHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientReplay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Replays and Battle Recording

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientSeasonType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extConstants)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientSelector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientSquadFinder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientSquadSelector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientSystemMessagesTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Platform and System Integration

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientTokenQuestsSubFormatters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientUserMissionPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientVehicleTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extConstants)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Vehicles

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientViewsForMonitoring

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, User Interface

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerCommon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerControlModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerCustomizationHangarDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Hangar and Garage, Vehicle Customization, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerDevReplayMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerDisplayedClassTagGetter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerDynamicObjectCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerFairplayVehicleBattleStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerGameControllers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerGuiItemsCacheInvalidators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerHangarEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Hangar and Garage

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerLimitedUITokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerLobbyContextMenuOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerLowPriorityWulfWindows

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Platform and System Integration

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerMessengerClientFormatters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extGuiConstants)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Social Features and Communication

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerMessengerServerFormatters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Social Features and Communication

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerNonReplayMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerPrbTypeForWotPlusAssistant

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadoutType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerPrebattleCtrlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerProviderBattleQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerQueueCtrlMatchmakerStatsName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matchmakerStatsSectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Matchmaker and Matchmaking, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerScaleformRequiredLibraries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerSettingsWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Resources and Configuration

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerSharedControllersRepository

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerSquadTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerSystemMessagesTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerVehicleTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerVehicleViewStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Vehicles

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerVseBattleResultsParser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.AbstractBattleMode.registerWinnerProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### grinch_common.grinch_battle_mode.Configs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "GRINCH_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### grinch_common.grinch_battle_mode.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_common.grinch_battle_mode.Configs"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### grinch_common.grinch_battle_mode.GameSeasonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.GameSeasonType", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.GrinchBattleMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_ARENA_BONUS_TYPE", 
    "_ARENA_GUI_TYPE", 
    "_BATTLE_RESULTS_CONFIG", 
    "_FAIRPLAY_VEHICLE_BATTLE_STATS_COMPONENT", 
    "_FORBIDDEN_VEHICLE_TAGS", 
    "_INVITATION_TYPE", 
    "_PREBATTLE_TYPE", 
    "_QUEUE_TYPE", 
    "_REQUIRED_VEHICLE_TAGS", 
    "_ROSTER_TYPE", 
    "_SEASON_MANAGER_TYPE", 
    "_SEASON_TYPE", 
    "_SEASON_TYPE_BY_NAME", 
    "_SM_TYPES", 
    "_SM_TYPE_BATTLE_RESULT", 
    "_UNIT_MGR_FLAGS", 
    "_rosterClass"
  ], 
  "bases": [
    "constants_utils.AbstractBattleMode"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.GrinchBattleMode._rosterClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.grinch_battle_mode.GrinchBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### grinch_common.grinch_battle_mode.INVITATION_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.INVITATION_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### grinch_common.grinch_battle_mode.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.QUEUE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### grinch_common.grinch_battle_mode.ROSTER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.ROSTER_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

### grinch_common.grinch_battle_mode.UNIT_MGR_FLAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.UNIT_MGR_FLAGS", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

## Relationships

- grinch_common.grinch_battle_mode.ARENA_BONUS_TYPE - **INHERITS** -> constants.ARENA_BONUS_TYPE (Runtime class __bases__)
- grinch_common.grinch_battle_mode.ARENA_BONUS_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch_common.grinch_battle_mode.GameSeasonType - **INHERITS** -> constants.GameSeasonType (Runtime class __bases__)
- grinch_common.grinch_battle_mode.GameSeasonType - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch_common.grinch_battle_mode - **IMPORTS** -> grinch_common.battle_results.grinch (Runtime module namespace reference)
- grinch_common.grinch_battle_mode.GrinchBattleMode - **INHERITS** -> constants_utils.AbstractBattleMode (Runtime class __bases__)
- grinch_common.grinch_battle_mode.GrinchBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.GrinchBattleMode._rosterClass (Runtime property descriptor)
- grinch_common.grinch_battle_mode.ARENA_GUI_TYPE - **INHERITS** -> constants.ARENA_GUI_TYPE (Runtime class __bases__)
- grinch_common.grinch_battle_mode.ARENA_GUI_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch_common.grinch_battle_mode.UNIT_MGR_FLAGS - **INHERITS** -> UnitBase.UNIT_MGR_FLAGS (Runtime class __bases__)
- grinch_common.grinch_battle_mode.UNIT_MGR_FLAGS - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch_common.grinch_battle_mode.INVITATION_TYPE - **INHERITS** -> constants.INVITATION_TYPE (Runtime class __bases__)
- grinch_common.grinch_battle_mode.INVITATION_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch_common.grinch_battle_mode.PREBATTLE_TYPE - **INHERITS** -> constants.PREBATTLE_TYPE (Runtime class __bases__)
- grinch_common.grinch_battle_mode.PREBATTLE_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch_common.grinch_battle_mode.QUEUE_TYPE - **INHERITS** -> constants.QUEUE_TYPE (Runtime class __bases__)
- grinch_common.grinch_battle_mode.QUEUE_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_modeSelectorItemsClass (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_platoonLayouts (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerMessengerServerFormatters (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientAdvancedChatComponent (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_battleEntry (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerBattleResultsConfig (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientViewsForMonitoring (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._server_invitationSquadExtraHandler (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerClient (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerVehicleViewStates (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_gfNotifications (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerProviderBattleQueue (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_customizationHangarDisabled (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerBattleEntry (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_sharedControllersRepository (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerDynamicObjectCache (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientTokenQuestsSubFormatters (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerSettingsWindow (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_prbEntityClass (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerCell (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientReplay (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_advancedChatComponent (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_battleChannelController (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_prebattleCtrlMode (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerGameControllers (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._rosterClass (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._server_unitAssemblerImpl (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerQueueCtrlMatchmakerStatsName (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_ammunitionSetupViews (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_bannerEntryPointLUIRule (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_hangarDynamicGuiProvider (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_controlModes (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerMessengerClientFormatters (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_dynamicViewsForMonitoring (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerScaleformRequiredLibraries (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerLimitedUITokens (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientLootBoxAutoOpenSubFormatters (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientSeasonType (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_selectorColumn (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientDynamicViewsForMonitoring (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientPlatoon (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._battleMgrConfig (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_LobbyContextMenuOptions (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_viewsForMonitoring (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_modeHiddenVehiclesCriteria (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_providerBattleQueue (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerBaseSeasonManager (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerGuiType (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientVehicleTags (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerVseBattleResultsParser (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_attackReasonToCode (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerLobbyContextMenuOptions (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerBattleResultSysMsgType (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_awardControllerHandlers (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerVehicleTags (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerWinnerProcessor (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientBattleResultReusabled (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerBattleResultsEntryState (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientEquipmentItems (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_notificationActionHandlers (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_platoonSearchViewClass (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._server_unitChecker (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientSquadFinder (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerBannerEntryPointValidatorMethod (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_bonusTokens (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_equipmentItemsTooltipMovies (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientAwardControllerHandlers (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_hangarPresetsReader (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerCommon (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_guiItemsCacheInvalidators (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_messengerClientFormatters (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._server_unitMethodRoles (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_battleResultsEntryState (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._server_unitCmdHandlers (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._server_unitAssemblerImplToQueue (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_prbEntryPointClass (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._server_unitConnector (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_lootBoxAutoOpenSubFormatters (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerPrbTypeForWotPlusAssistant (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerSquadTypes (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_battleControllersRepository (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_hangarEventBannerType (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerDisplayedClassTagGetter (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_limitedUITokensInfos (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerBattleChannelController (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_unitMembersOrderKey (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_ammunitionPanelViews (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_arenaDescrClass (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._server_unitAssemblerImplToChecker (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_gameControllers (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_lobbyRequiredLibraries (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_bannerEntryPointValidatorMethod (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_platoonViewClass (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_platoonWelcomeViewClass (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerNonReplayMode (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerBase (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_battleResultsReusables (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientNotificationHandlers (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_arenaInfoKeys (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerCustomizationHangarDecorator (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientUserMissionPlugins (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerBaseUnit (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerAmmunitionPanelViews (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_seasonControllerHandler (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerAmmunitionSetupViews (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_prbSquadEntryPointClass (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientSquadSelector (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_battleRequiredLibraries (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_userMissionPlugins (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_DynamicObjectCacheClass (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientGamefaceNotifications (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerHangarEventBanner (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_squadFinderClass (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerSharedControllersRepository (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerLowPriorityWulfWindows (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerGuiItemsCacheInvalidators (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientArenaInfoKeys (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerSystemMessagesTypes (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_selectorItemsCreator (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_prbSquadEntityClass (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_canSelectPrbEntity (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientSelector (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerBaseSeasonType (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_selectorSquadItemsCreator (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_equipmentItems (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerBannerEntryPointLUIRule (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_equipmentTriggers (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_readyVehicleCheckers (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerAutoMaintenanceSysMsgType (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_battleResultStatsCtrlClass (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerDevReplayMode (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_vehicleViewStates (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientBonusTokens (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientHangarPresets (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_lowPriorityWulfWindows (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_messengerServerFormatters (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerAttackReasonToCode (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._server_canCreateUnitMgr (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_displayedClassTagGetter (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerControlModes (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_PROPERTY** -> grinch_common.grinch_battle_mode.AbstractBattleMode._client_tokenQuestsSubFormatters (Runtime property descriptor)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerBattleControllersRepository (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerFairplayVehicleBattleStats (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientSystemMessagesTypes (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerPrebattleCtrlMode (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientBattleResultsCtrl (Runtime class dictionary)
- grinch_common.grinch_battle_mode.AbstractBattleMode - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.AbstractBattleMode.registerClientEquipmentTriggers (Runtime class dictionary)
- grinch_common.grinch_battle_mode.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- grinch_common.grinch_battle_mode.Configs - **DECLARES_METHOD** -> grinch_common.grinch_battle_mode.Configs._member_type_ (Runtime class dictionary)
- grinch_common.grinch_battle_mode.ROSTER_TYPE - **INHERITS** -> UnitBase.ROSTER_TYPE (Runtime class __bases__)
- grinch_common.grinch_battle_mode.ROSTER_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)