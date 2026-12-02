# last_stand_common.last_stand_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand_common.last_stand_constants
- **Objects:** 249
- **Updated:** 2026-12-02 11:21:41

## Objects

### last_stand_common.last_stand_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/common/last_stand_common/last_stand_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 97, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_BONUS_TYPE_CAPS", 
    "ARENA_BONUS_TYPE_TO_LEVEL", 
    "ARENA_GUI_TYPE", 
    "ARTEFACT_ID_MASK", 
    "ATTACK_REASON", 
    "AbstractBattleMode", 
    "ArtefactType", 
    "ArtefactTypeOpen", 
    "ArtefactsSettings", 
    "BATTLE_EVENT_TYPE", 
    "BET", 
    "BOOSTER_FACTOR_NAMES", 
    "BOOSTER_FACTOR_OPERATIONS", 
    "BattleChatCommandExtProcessorType", 
    "BoostersSettings", 
    "CLIENT_UNIT_CMD", 
    "CONTINUOUS_TURRET_ROTATION_TAG", 
    "CURRENT_QUEUE_TYPE_KEY", 
    "ConstInjector", 
    "DAMAGE_INFO_CODES_PER_ATTACK_REASON", 
    "DEFAULT_DIFFICULTY_MODIFIER", 
    "DEFAULT_UNIT_DIFFICULTY_LEVELS", 
    "DailyMissionsSettings", 
    "DamageResistanceReason", 
    "DifficultyLevelToken", 
    "DifficultyMissionsSettings", 
    "ENEMY_ROLE_TAG_PREFIX", 
    "ExtBattleChatCommand", 
    "FORBIDDEN_VEHICLE_TAGS", 
    "INVALID_BATTLE_PLACE", 
    "INVALID_PHASE", 
    "INVITATION_TYPE", 
    "LAST_STAND_ARENA_BONUS_TYPES", 
    "LAST_STAND_BATTLE_PARAMS_KEY", 
    "LAST_STAND_GAME_PARAMS_KEY", 
    "LAST_STAND_QUEUE_TYPES", 
    "LSBuffSequenceVisibilityMode", 
    "LSMarkerComponentNames", 
    "LSMarkersType", 
    "LSRepairReason", 
    "LSSoulsChangeReason", 
    "LS_ADD_PARAM_BOOSTERS_KEY", 
    "LS_BATTLE_CHAT_COMMANDS", 
    "LS_BATTLE_CHAT_COMMAND_SETTINGS", 
    "LS_BOMBER_ACTIVATE_REASON", 
    "LS_BOSS_ROLE_TAG", 
    "LS_BUILT_IN_EQUIPMENT", 
    "LS_CHAT_CHANNELS", 
    "LS_DEFAULT_AUTO_MAINTENANCE", 
    "LS_EMPTY_SLOTS_EQ", 
    "LS_EXTRA_DATA_BOOSTERS_KEY", 
    "LS_INFO_PDATA_KEY", 
    "LS_INVENTORY_PDATA_KEY", 
    "LS_OBELISK_ACTIVE_TIME", 
    "LS_OBELISK_VEH_MARKER", 
    "LS_PLAYER_INFO_BOOSTERS_KEY", 
    "LS_QUESTS_PREFIX", 
    "LS_ROLE_PREFIX", 
    "LS_TOKENS_PREFIX", 
    "LS_VEHILCE_DAILY_QUEST", 
    "LastStandBattleMode", 
    "MarkerType", 
    "MsgDataCacheKeys", 
    "OBELISK_ROLE_TAG", 
    "PLAYERS_TEAM", 
    "PREBATTLE_TYPE", 
    "PREBATTLE_TYPE_TO_UNIT_ASSEMBLER", 
    "ProgressPointsSettings", 
    "QUEUE_TYPE", 
    "QUEUE_TYPE_TO_TOKEN_DIFFICULTY_LEVEL", 
    "REQUIRED_VEHICLE_TAGS", 
    "ROSTER_TYPE", 
    "SOULS_CHANGE_REASON_TO_BOOSTER_FACTOR_NAMES", 
    "ShopSettings", 
    "StoryPointsSettings", 
    "TOKEN_DIFFICULTY_LEVEL_TO_QUEUE_TYPE", 
    "UNIT_ASSEMBLER_CONFIG_NAME", 
    "UNIT_ASSEMBLER_IMPL_TO_CONFIG", 
    "UNIT_DIFFICULTY_LEVELS_KEY", 
    "UNIT_INFO_BOOSTERS_KEY", 
    "UNIT_LS_EXTRA_DATA_KEY", 
    "UNIT_MGR_FLAGS", 
    "UnitAssemblerImplType", 
    "UnitBase", 
    "absolute_import", 
    "arena_bonus_type_caps", 
    "constants", 
    "enum", 
    "ls_results", 
    "registerLoggingParams"
  ]
}

### last_stand_common.last_stand_constants.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_BONUS_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic

### last_stand_common.last_stand_constants.ARENA_BONUS_TYPE_CAPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LAST_STAND", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "arena_bonus_type_caps.ARENA_BONUS_TYPE_CAPS", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic

### last_stand_common.last_stand_constants.ARENA_BONUS_TYPE_CAPS._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.ARENA_BONUS_TYPE_CAPS"
}

**Additional Topics:** Battle Logic

### last_stand_common.last_stand_constants.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic

### last_stand_common.last_stand_constants.ARTEFACT_ID_MASK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ls_artefact:{index}:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.ATTACK_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "LS_ABILITY_AOE_DAMAGE", 
    "LS_ABILITY_IGNITE", 
    "LS_ABILITY_VAMPIRE", 
    "LS_BOMBER_EXPLOSION", 
    "LS_DEATH_PIT", 
    "LS_EXTRA_DAMAGE_SITUATIONAL", 
    "LS_LEAVER", 
    "LS_OBELISK_DAMAGE_TRANSFER", 
    "LS_PASSIVE_IGNITE", 
    "LS_PASSIVE_VAMPIRE", 
    "LS_PHASE_TIMER", 
    "LS_SHOT_AOE_DAMAGE", 
    "LS_SHOT_AOE_DRAIN_ENEMY_HP", 
    "LS_SHOT_AOE_STUN", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ATTACK_REASON", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand_common.last_stand_constants.ATTACK_REASON._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.ATTACK_REASON"
}

### last_stand_common.last_stand_constants.AbstractBattleMode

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

### last_stand_common.last_stand_constants.AbstractBattleMode._battleMgrConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Resources and Configuration

### last_stand_common.last_stand_constants.AbstractBattleMode._client_DynamicObjectCacheClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_LobbyContextMenuOptions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Localization and Text

### last_stand_common.last_stand_constants.AbstractBattleMode._client_advancedChatComponent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### last_stand_common.last_stand_constants.AbstractBattleMode._client_ammunitionPanelViews

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_ammunitionSetupViews

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### last_stand_common.last_stand_constants.AbstractBattleMode._client_arenaDescrClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_arenaInfoKeys

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_attackReasonToCode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_awardControllerHandlers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### last_stand_common.last_stand_constants.AbstractBattleMode._client_bannerEntryPointLUIRule

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_bannerEntryPointValidatorMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_battleChannelController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### last_stand_common.last_stand_constants.AbstractBattleMode._client_battleControllersRepository

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### last_stand_common.last_stand_constants.AbstractBattleMode._client_battleEntry

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_battleRequiredLibraries

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_battleResultStatsCtrlClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_battleResultsEntryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_battleResultsReusables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_bonusTokens

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_canSelectPrbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, BigWorld Engine, Client-Server Communication, Entities and Components

### last_stand_common.last_stand_constants.AbstractBattleMode._client_controlModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_customizationHangarDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Hangar and Garage, Battle Logic, Client-Server Communication, Vehicle Customization

### last_stand_common.last_stand_constants.AbstractBattleMode._client_displayedClassTagGetter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_dynamicViewsForMonitoring

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### last_stand_common.last_stand_constants.AbstractBattleMode._client_equipmentItems

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_equipmentItemsTooltipMovies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_equipmentTriggers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_gameControllers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### last_stand_common.last_stand_constants.AbstractBattleMode._client_gfNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Social Features and Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_guiItemsCacheInvalidators

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_hangarDynamicGuiProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Hangar and Garage

### last_stand_common.last_stand_constants.AbstractBattleMode._client_hangarEventBannerType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Events and Handlers

### last_stand_common.last_stand_constants.AbstractBattleMode._client_hangarPresetsReader

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Hangar and Garage

### last_stand_common.last_stand_constants.AbstractBattleMode._client_limitedUITokensInfos

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_lobbyRequiredLibraries

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_lootBoxAutoOpenSubFormatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_lowPriorityWulfWindows

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### last_stand_common.last_stand_constants.AbstractBattleMode._client_messengerClientFormatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Social Features and Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_messengerServerFormatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Battle Logic, Social Features and Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_modeHiddenVehiclesCriteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Vehicles

### last_stand_common.last_stand_constants.AbstractBattleMode._client_modeSelectorItemsClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_notificationActionHandlers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Events and Handlers

### last_stand_common.last_stand_constants.AbstractBattleMode._client_platoonLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_platoonSearchViewClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### last_stand_common.last_stand_constants.AbstractBattleMode._client_platoonViewClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### last_stand_common.last_stand_constants.AbstractBattleMode._client_platoonWelcomeViewClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### last_stand_common.last_stand_constants.AbstractBattleMode._client_prbEntityClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, BigWorld Engine, Client-Server Communication, Entities and Components

### last_stand_common.last_stand_constants.AbstractBattleMode._client_prbEntryPointClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_prbSquadEntityClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, BigWorld Engine, Client-Server Communication, Entities and Components

### last_stand_common.last_stand_constants.AbstractBattleMode._client_prbSquadEntryPointClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_prebattleCtrlMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_providerBattleQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Matchmaker and Matchmaking

### last_stand_common.last_stand_constants.AbstractBattleMode._client_readyVehicleCheckers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Vehicles

### last_stand_common.last_stand_constants.AbstractBattleMode._client_seasonControllerHandler

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### last_stand_common.last_stand_constants.AbstractBattleMode._client_selectorColumn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_selectorItemsCreator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_selectorSquadItemsCreator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_sharedControllersRepository

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### last_stand_common.last_stand_constants.AbstractBattleMode._client_squadFinderClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_tokenQuestsSubFormatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Missions and Objectives

### last_stand_common.last_stand_constants.AbstractBattleMode._client_unitMembersOrderKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._client_userMissionPlugins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Missions and Objectives

### last_stand_common.last_stand_constants.AbstractBattleMode._client_vehicleViewStates

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### last_stand_common.last_stand_constants.AbstractBattleMode._client_viewsForMonitoring

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### last_stand_common.last_stand_constants.AbstractBattleMode._rosterClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Matchmaker and Matchmaking

### last_stand_common.last_stand_constants.AbstractBattleMode._server_canCreateUnitMgr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._server_invitationSquadExtraHandler

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Events and Handlers

### last_stand_common.last_stand_constants.AbstractBattleMode._server_unitAssemblerImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._server_unitAssemblerImplToChecker

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._server_unitAssemblerImplToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Matchmaker and Matchmaking

### last_stand_common.last_stand_constants.AbstractBattleMode._server_unitChecker

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._server_unitCmdHandlers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Events and Handlers

### last_stand_common.last_stand_constants.AbstractBattleMode._server_unitConnector

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode._server_unitMethodRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode.registerAmmunitionPanelViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Battle Logic

### last_stand_common.last_stand_constants.AbstractBattleMode.registerAmmunitionSetupViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, User Interface

### last_stand_common.last_stand_constants.AbstractBattleMode.registerAttackReasonToCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### last_stand_common.last_stand_constants.AbstractBattleMode.registerAutoMaintenanceSysMsgType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### last_stand_common.last_stand_constants.AbstractBattleMode.registerBannerEntryPointLUIRule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### last_stand_common.last_stand_constants.AbstractBattleMode.registerBannerEntryPointValidatorMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### last_stand_common.last_stand_constants.AbstractBattleMode.registerBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### last_stand_common.last_stand_constants.AbstractBattleMode.registerBaseSeasonManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### last_stand_common.last_stand_constants.AbstractBattleMode.registerBaseSeasonType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extConstants)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### last_stand_common.last_stand_constants.AbstractBattleMode.registerBaseUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### last_stand_common.last_stand_constants.AbstractBattleMode.registerBattleChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components

### last_stand_common.last_stand_constants.AbstractBattleMode.registerBattleControllersRepository

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### last_stand_common.last_stand_constants.AbstractBattleMode.registerBattleEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### last_stand_common.last_stand_constants.AbstractBattleMode.registerBattleResultSysMsgType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### last_stand_common.last_stand_constants.AbstractBattleMode.registerBattleResultsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Resources and Configuration

### last_stand_common.last_stand_constants.AbstractBattleMode.registerBattleResultsEntryState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### last_stand_common.last_stand_constants.AbstractBattleMode.registerCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientAdvancedChatComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientArenaInfoKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientAwardControllerHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientBattleResultReusabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientBattleResultsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientBonusTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientDynamicViewsForMonitoring

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientEquipmentItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientEquipmentTriggers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientGamefaceNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Social Features and Communication

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientHangarPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Hangar and Garage

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientLootBoxAutoOpenSubFormatters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientNotificationHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Events and Handlers

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientReplay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Replays and Battle Recording

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientSeasonType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extConstants)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientSelector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientSquadFinder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientSquadSelector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientSystemMessagesTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Platform and System Integration

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientTokenQuestsSubFormatters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Missions and Objectives

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientUserMissionPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Missions and Objectives

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientVehicleTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extConstants)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Vehicles

### last_stand_common.last_stand_constants.AbstractBattleMode.registerClientViewsForMonitoring

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### last_stand_common.last_stand_constants.AbstractBattleMode.registerCommon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### last_stand_common.last_stand_constants.AbstractBattleMode.registerControlModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### last_stand_common.last_stand_constants.AbstractBattleMode.registerCustomizationHangarDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Hangar and Garage, Battle Logic, Vehicle Customization

### last_stand_common.last_stand_constants.AbstractBattleMode.registerDevReplayMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Replays and Battle Recording

### last_stand_common.last_stand_constants.AbstractBattleMode.registerDisplayedClassTagGetter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### last_stand_common.last_stand_constants.AbstractBattleMode.registerDynamicObjectCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### last_stand_common.last_stand_constants.AbstractBattleMode.registerFairplayVehicleBattleStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Vehicles

### last_stand_common.last_stand_constants.AbstractBattleMode.registerGameControllers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components

### last_stand_common.last_stand_constants.AbstractBattleMode.registerGuiItemsCacheInvalidators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### last_stand_common.last_stand_constants.AbstractBattleMode.registerGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### last_stand_common.last_stand_constants.AbstractBattleMode.registerHangarEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Events and Handlers, Hangar and Garage

### last_stand_common.last_stand_constants.AbstractBattleMode.registerLimitedUITokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### last_stand_common.last_stand_constants.AbstractBattleMode.registerLobbyContextMenuOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Localization and Text

### last_stand_common.last_stand_constants.AbstractBattleMode.registerLowPriorityWulfWindows

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, User Interface, Platform and System Integration

### last_stand_common.last_stand_constants.AbstractBattleMode.registerMessengerClientFormatters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extGuiConstants)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Social Features and Communication

### last_stand_common.last_stand_constants.AbstractBattleMode.registerMessengerServerFormatters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Social Features and Communication

### last_stand_common.last_stand_constants.AbstractBattleMode.registerNonReplayMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Replays and Battle Recording

### last_stand_common.last_stand_constants.AbstractBattleMode.registerPrbTypeForWotPlusAssistant

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadoutType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### last_stand_common.last_stand_constants.AbstractBattleMode.registerPrebattleCtrlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### last_stand_common.last_stand_constants.AbstractBattleMode.registerProviderBattleQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Matchmaker and Matchmaking

### last_stand_common.last_stand_constants.AbstractBattleMode.registerQueueCtrlMatchmakerStatsName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matchmakerStatsSectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Matchmaker and Matchmaking, Battle Logic

### last_stand_common.last_stand_constants.AbstractBattleMode.registerScaleformRequiredLibraries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, User Interface

### last_stand_common.last_stand_constants.AbstractBattleMode.registerSettingsWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, User Interface, Resources and Configuration

### last_stand_common.last_stand_constants.AbstractBattleMode.registerSharedControllersRepository

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components

### last_stand_common.last_stand_constants.AbstractBattleMode.registerSquadTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### last_stand_common.last_stand_constants.AbstractBattleMode.registerSystemMessagesTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Platform and System Integration

### last_stand_common.last_stand_constants.AbstractBattleMode.registerVehicleTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Vehicles

### last_stand_common.last_stand_constants.AbstractBattleMode.registerVehicleViewStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, User Interface, Vehicles

### last_stand_common.last_stand_constants.AbstractBattleMode.registerVseBattleResultsParser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### last_stand_common.last_stand_constants.AbstractBattleMode.registerWinnerProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Platform and System Integration

### last_stand_common.last_stand_constants.ArtefactType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "FINAL", 
    "KING_REWARD", 
    "SOUND", 
    "TEXT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.last_stand_constants.ArtefactTypeOpen

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "AUTOMATICALLY", 
    "MANUALLY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.last_stand_constants.ArtefactsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ARTEFACT", 
    "QUEST_PREFIX", 
    "TOKEN_PREFIX", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_common.last_stand_constants.BATTLE_EVENT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "LS_GAMEPLAY_ACTION", 
    "_extra_attrs"
  ], 
  "bases": [
    "BattleFeedbackCommon.BATTLE_EVENT_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Events and Handlers

### last_stand_common.last_stand_constants.BET

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ALL", 
    "BASE_CAPTURE_BLOCKED", 
    "BASE_CAPTURE_DROPPED", 
    "BASE_CAPTURE_POINTS", 
    "CRIT", 
    "CRITS_EVENTS", 
    "DAMAGE", 
    "DAMAGE_EVENTS", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "DETECTED", 
    "DISCLOSED_ATTACK_REASON_IDS", 
    "ENEMY_SECTOR_CAPTURED", 
    "EQUIPMENT_EVENTS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_IF_TARGET_INVISIBLE", 
    "INSPIRE_ASSIST", 
    "KILL", 
    "LS_GAMEPLAY_ACTION", 
    "MULTI_STUN", 
    "POINTS_EVENTS", 
    "RADIO_ASSIST", 
    "RECEIVED_CRIT", 
    "RECEIVED_DAMAGE", 
    "SMOKE_ASSIST", 
    "SPOTTED", 
    "STUN_ASSIST", 
    "STUN_EVENTS", 
    "TANKING", 
    "TARGET_EVENTS", 
    "TARGET_POINTS_EVENTS", 
    "TARGET_VISIBILITY", 
    "TRACK_ASSIST", 
    "VEHICLE_HEALTH_ADDED", 
    "VISIBILITY_EVENTS", 
    "packCrits", 
    "packDamage", 
    "packVisibility", 
    "unpackAttackReason", 
    "unpackCrits", 
    "unpackDamage", 
    "unpackEntityDamage", 
    "unpackVisibility"
  ], 
  "bases": []
}

### last_stand_common.last_stand_constants.BET.packCrits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.BET"
}

### last_stand_common.last_stand_constants.BET.packDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.BET"
}

**Additional Topics:** Damage and Destruction

### last_stand_common.last_stand_constants.BET.packVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isVisible, isDirect, isRoleAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.BET"
}

**Additional Topics:** Detection and Visibility

### last_stand_common.last_stand_constants.BET.unpackAttackReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.BET"
}

### last_stand_common.last_stand_constants.BET.unpackCrits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedCrits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.BET"
}

### last_stand_common.last_stand_constants.BET.unpackDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.BET"
}

**Additional Topics:** Damage and Destruction

### last_stand_common.last_stand_constants.BET.unpackEntityDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.BET"
}

**Additional Topics:** BigWorld Engine, Damage and Destruction, Entities and Components

### last_stand_common.last_stand_constants.BET.unpackVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedVisibility)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.BET"
}

**Additional Topics:** Detection and Visibility

### last_stand_common.last_stand_constants.BOOSTER_FACTOR_NAMES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ABILITY_COST", 
    "ABILITY_DURATION", 
    "ABILITY_RADIUS", 
    "ALL", 
    "HEAL", 
    "OBELISK_TRANSLATED_DAMAGE", 
    "PICK_UP_RADIUS", 
    "PICK_UP_SOULS", 
    "RECEIVE_SOULS_AFTER_WAVE", 
    "RESTORE_SOULS_ON_RESPAWN", 
    "RETENTION_FACTORS", 
    "SOULS_CAPACITY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.last_stand_constants.BOOSTER_FACTOR_OPERATIONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ADD", 
    "ADD_PERCENT", 
    "ALL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

### last_stand_common.last_stand_constants.BattleChatCommandExtProcessorType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ALLY_PLAYER", 
    "COMMENDATIONS_PLAYER", 
    "ENEMY_PLAYER", 
    "NO_PROCESS_COMMAND", 
    "TEAM_BROADCAST", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Platform and System Integration, Social Features and Communication

### last_stand_common.last_stand_constants.BattleChatCommandExtProcessorType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.BattleChatCommandExtProcessorType"
}

**Additional Topics:** Battle Logic, Platform and System Integration, Social Features and Communication

### last_stand_common.last_stand_constants.BoostersSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "BONUS_NAME", 
    "TOKEN_PREFIX", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_common.last_stand_constants.CLIENT_UNIT_CMD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "SET_LS_UNIT_DIFFICULTY_LEVEL", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.CLIENT_UNIT_CMD", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Client-Server Communication

### last_stand_common.last_stand_constants.CONTINUOUS_TURRET_ROTATION_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ls_continuous_turret_rotation

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Turrets and Guns

### last_stand_common.last_stand_constants.CURRENT_QUEUE_TYPE_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

currentQueueType

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Matchmaker and Matchmaking

### last_stand_common.last_stand_constants.ConstInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_const_type", 
    "_extra_attrs", 
    "_isEligible", 
    "getExtraAttrs", 
    "inject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.last_stand_constants.ConstInjector._isEligible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.ConstInjector"
}

### last_stand_common.last_stand_constants.ConstInjector.getExtraAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.ConstInjector"
}

**Additional Topics:** Localization and Text

### last_stand_common.last_stand_constants.ConstInjector.inject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.ConstInjector"
}

### last_stand_common.last_stand_constants.DEFAULT_DIFFICULTY_MODIFIER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### last_stand_common.last_stand_constants.DailyMissionsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BADGE_MISSION_QUEST", 
    "DAILY_MISSION_QUEST_PREFIX", 
    "DAILY_MISSION_TOKEN_FORMAT", 
    "DAILY_MISSION_TOKEN_PREFIX", 
    "DAILY_MISSION_TOKEN_TTL", 
    "TOKEN_LIMIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Resources and Configuration, XML and Game Configuration

### last_stand_common.last_stand_constants.DamageResistanceReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "LS_DAMAGE_SHIELD", 
    "LS_INVISIBILITY_BUFF", 
    "LS_MODULES_INVULNERABILITY_BUFF", 
    "LS_NITRO", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.DamageResistanceReason", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Damage and Destruction

### last_stand_common.last_stand_constants.DifficultyLevelToken

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ACCESS_REQUIRED", 
    "ALL_LEVELS", 
    "ALWAYS_AVIABLED", 
    "EASY", 
    "HARD", 
    "MEDIUM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.last_stand_constants.DifficultyMissionsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "DIFFICULTY_MISSISONS_QUEST_PREFFIX", 
    "DIFFICULTY_MISSISONS_QUEST_TPL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives, Resources and Configuration, XML and Game Configuration

### last_stand_common.last_stand_constants.ENEMY_ROLE_TAG_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lsrole_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.ExtBattleChatCommand

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ExtBattleChatCommand(name, markerType, cooldownPeriod, processorType, msgText, vehMarker, senderVehMarker, soundNotification, msgOnMarker, soundNotificationReply)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "cooldownPeriod", 
    "markerType", 
    "msgOnMarker", 
    "msgText", 
    "name", 
    "processorType", 
    "senderVehMarker", 
    "soundNotification", 
    "soundNotificationReply", 
    "vehMarker"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Social Features and Communication, Sound and Audio, Battle Logic, Battle Interface and HUD

### last_stand_common.last_stand_constants.ExtBattleChatCommand._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.ExtBattleChatCommand"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### last_stand_common.last_stand_constants.ExtBattleChatCommand._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ExtBattleChatCommand object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.ExtBattleChatCommand"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### last_stand_common.last_stand_constants.ExtBattleChatCommand._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ExtBattleChatCommand object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.ExtBattleChatCommand"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### last_stand_common.last_stand_constants.ExtBattleChatCommand.cooldownPeriod

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.ExtBattleChatCommand"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### last_stand_common.last_stand_constants.ExtBattleChatCommand.markerType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.ExtBattleChatCommand"
}

**Additional Topics:** Battle Logic, Battle Interface and HUD, Social Features and Communication

### last_stand_common.last_stand_constants.ExtBattleChatCommand.msgOnMarker

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.ExtBattleChatCommand"
}

**Additional Topics:** Battle Logic, Battle Interface and HUD, Social Features and Communication

### last_stand_common.last_stand_constants.ExtBattleChatCommand.msgText

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.ExtBattleChatCommand"
}

**Additional Topics:** Battle Logic, Localization and Text, Social Features and Communication

### last_stand_common.last_stand_constants.ExtBattleChatCommand.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.ExtBattleChatCommand"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### last_stand_common.last_stand_constants.ExtBattleChatCommand.processorType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.ExtBattleChatCommand"
}

**Additional Topics:** Battle Logic, Platform and System Integration, Social Features and Communication

### last_stand_common.last_stand_constants.ExtBattleChatCommand.senderVehMarker

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.ExtBattleChatCommand"
}

**Additional Topics:** Battle Logic, Battle Interface and HUD, Social Features and Communication

### last_stand_common.last_stand_constants.ExtBattleChatCommand.soundNotification

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.ExtBattleChatCommand"
}

**Additional Topics:** Social Features and Communication, Sound and Audio, Battle Logic

### last_stand_common.last_stand_constants.ExtBattleChatCommand.soundNotificationReply

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.ExtBattleChatCommand"
}

**Additional Topics:** Social Features and Communication, Sound and Audio, Battle Logic

### last_stand_common.last_stand_constants.ExtBattleChatCommand.vehMarker

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.ExtBattleChatCommand"
}

**Additional Topics:** Battle Logic, Battle Interface and HUD, Social Features and Communication

### last_stand_common.last_stand_constants.INVALID_BATTLE_PLACE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic

### last_stand_common.last_stand_constants.INVALID_PHASE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### last_stand_common.last_stand_constants.INVITATION_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.INVITATION_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand_common.last_stand_constants.LAST_STAND_BATTLE_PARAMS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

last_stand_battle_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic

### last_stand_common.last_stand_constants.LAST_STAND_GAME_PARAMS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

last_stand_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.LSBuffSequenceVisibilityMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ALL", 
    "NONE", 
    "OTHERS", 
    "SELF", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Detection and Visibility

### last_stand_common.last_stand_constants.LSBuffSequenceVisibilityMode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.LSBuffSequenceVisibilityMode"
}

**Additional Topics:** Battle Modes and Scenarios, Detection and Visibility, Localization and Text

### last_stand_common.last_stand_constants.LSMarkerComponentNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CAMP", 
    "MAGNUS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Battle Interface and HUD

### last_stand_common.last_stand_constants.LSMarkersType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CAMP", 
    "MAGNUS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Interface and HUD

### last_stand_common.last_stand_constants.LSRepairReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BASIC_REPAIR", 
    "NONE", 
    "REPAIR_BY_AOE_ABILITY_VAMPIRE", 
    "REPAIR_BY_AOE_TEAM_REPAIR_KIT", 
    "REPAIR_BY_INFINITE_REGENERATION", 
    "REPAIR_BY_OBELISK", 
    "REPAIR_BY_PASSIVE_VAMPIRE", 
    "REPAIR_BY_SELF_SITUATIONAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.last_stand_constants.LSSoulsChangeReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CAPACITY", 
    "CHEAT", 
    "COLLECTOR", 
    "COLLECTOR_RESET", 
    "EQUIPMENT_USED", 
    "INITIAL_GRANT", 
    "PHASE_PROGRESS", 
    "PHASE_START", 
    "PICK_UP", 
    "RESPAWN", 
    "VEHICLE_DEATH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.last_stand_constants.LS_ADD_PARAM_BOOSTERS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

LS_ArenaBoosters

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.LS_BATTLE_CHAT_COMMANDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "LS_OBELISK", 
    "LS_OBELISK_HELP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Social Features and Communication

### last_stand_common.last_stand_constants.LS_BOSS_ROLE_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lsrole_boss

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.LS_CHAT_CHANNELS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "LS_CHAT_CHANNEL", 
    "LS_CHAT_CHANNEL_EASY", 
    "LS_CHAT_CHANNEL_HARD", 
    "LS_CHAT_CHANNEL_MEDIUM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### last_stand_common.last_stand_constants.LS_DEFAULT_AUTO_MAINTENANCE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### last_stand_common.last_stand_constants.LS_EXTRA_DATA_BOOSTERS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

LS_ArenaBoosters

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.LS_INFO_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

LS_info

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.LS_INVENTORY_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

LS_inventory

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.LS_OBELISK_ACTIVE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### last_stand_common.last_stand_constants.LS_OBELISK_VEH_MARKER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lsObelisk

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Interface and HUD

### last_stand_common.last_stand_constants.LS_PLAYER_INFO_BOOSTERS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

LS_boostersInfo

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.LS_QUESTS_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ls_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives

### last_stand_common.last_stand_constants.LS_ROLE_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ls_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.LS_TOKENS_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ls_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.LS_VEHILCE_DAILY_QUEST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ls_vehicle_daily_quest:points

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives

### last_stand_common.last_stand_constants.LastStandBattleMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_ARENA_BONUS_TYPE", 
    "_ARENA_GUI_TYPE", 
    "_BATTLE_MGR_NAME", 
    "_BATTLE_PARAMS_KEY", 
    "_BATTLE_RESULTS_CONFIG", 
    "_CLIENT_SM_TYPES", 
    "_FAIRPLAY_VEHICLE_BATTLE_STATS_COMPONENT", 
    "_FORBIDDEN_VEHICLE_TAGS", 
    "_GAME_PARAMS_KEY", 
    "_INVITATION_TYPE", 
    "_PREBATTLE_TYPE", 
    "_QUEUE_TYPE", 
    "_REQUIRED_VEHICLE_TAGS", 
    "_ROSTER_TYPE", 
    "_SM_TYPES", 
    "_SM_TYPE_AUTO_MAINTENANCE", 
    "_SM_TYPE_BATTLE_PASS_POINTS_MESSAGE", 
    "_SM_TYPE_BATTLE_RESULT", 
    "_SM_TYPE_DIFFICULTY_OPEN_MESSAGE", 
    "_SM_TYPE_LS_INVOICE_RECEIVED", 
    "_SM_TYPE_PROGRESS_POINTS_MESSAGE", 
    "_SM_TYPE_PURCHASE_BUNDLE_FOR_GOLD_MESSAGE", 
    "_SM_TYPE_REWARD_CONGRATS", 
    "_UNIT_MGR_FLAGS", 
    "_UNIT_MGR_NAME", 
    "_client_attackReasonToCode", 
    "_rosterClass"
  ], 
  "bases": [
    "constants_utils.AbstractBattleMode"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### last_stand_common.last_stand_constants.LastStandBattleMode._client_attackReasonToCode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.LastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### last_stand_common.last_stand_constants.LastStandBattleMode._rosterClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.last_stand_constants.LastStandBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Matchmaker and Matchmaking

### last_stand_common.last_stand_constants.MarkerType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BASE_MARKER_TYPE", 
    "HEADQUARTER_MARKER_TYPE", 
    "INVALID_MARKER_TYPE", 
    "LOCATION_MARKER_TYPE", 
    "NON_INTERACTIVE", 
    "TARGET_POINT_MARKER_TYPE", 
    "VEHICLE_MARKER_TYPE", 
    "ZONE_MARKER_TYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getEnumValueByName"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Interface and HUD

### last_stand_common.last_stand_constants.MarkerType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.MarkerType"
}

**Additional Topics:** Battle Interface and HUD

### last_stand_common.last_stand_constants.MarkerType.getEnumValueByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (markerTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand_common.last_stand_constants.MarkerType"
}

**Additional Topics:** Battle Interface and HUD

### last_stand_common.last_stand_constants.MsgDataCacheKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "ARTEFACTS", 
    "DIFFICULTIES", 
    "DIFFICULTY_MISSISONS", 
    "NARRATIVE_STORY_POINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.last_stand_constants.OBELISK_ROLE_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lsrole_obelisk

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.PLAYERS_TEAM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### last_stand_common.last_stand_constants.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic

### last_stand_common.last_stand_constants.ProgressPointsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BONUS_NAME", 
    "NOTIFY_TOKEN", 
    "TOKEN", 
    "TOKEN_LIMIT", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_common.last_stand_constants.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.QUEUE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking

### last_stand_common.last_stand_constants.ROSTER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.ROSTER_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking

### last_stand_common.last_stand_constants.ShopSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "PURCHASED_SUFFIX", 
    "SHOP_BUNDLE_PREFFIX", 
    "TOKEN_TTL", 
    "WG_MONEY_CALLBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Store and Purchases, XML and Game Configuration

### last_stand_common.last_stand_constants.StoryPointsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "TOKEN_LIMIT", 
    "TOKEN_PREFIX", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### last_stand_common.last_stand_constants.UNIT_ASSEMBLER_CONFIG_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

last_stand

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration

### last_stand_common.last_stand_constants.UNIT_DIFFICULTY_LEVELS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

LS_difficultyLevels

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.UNIT_INFO_BOOSTERS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

LS_boostersInfo

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.UNIT_LS_EXTRA_DATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

LS_Data

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### last_stand_common.last_stand_constants.UNIT_MGR_FLAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.UNIT_MGR_FLAGS", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand_common.last_stand_constants.UnitAssemblerImplType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.UnitAssemblerImplType", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand_common.last_stand_constants.registerLoggingParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

## Relationships

- last_stand_common.last_stand_constants.BoostersSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.BATTLE_EVENT_TYPE - **INHERITS** -> BattleFeedbackCommon.BATTLE_EVENT_TYPE (Runtime class __bases__)
- last_stand_common.last_stand_constants.BATTLE_EVENT_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand_common.last_stand_constants.ArtefactType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.UnitAssemblerImplType - **INHERITS** -> UnitBase.UnitAssemblerImplType (Runtime class __bases__)
- last_stand_common.last_stand_constants.UnitAssemblerImplType - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand_common.last_stand_constants.LastStandBattleMode - **INHERITS** -> constants_utils.AbstractBattleMode (Runtime class __bases__)
- last_stand_common.last_stand_constants.LastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.LastStandBattleMode._rosterClass (Runtime property descriptor)
- last_stand_common.last_stand_constants.LastStandBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.LastStandBattleMode._client_attackReasonToCode (Runtime property descriptor)
- last_stand_common.last_stand_constants.BattleChatCommandExtProcessorType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand_common.last_stand_constants.BattleChatCommandExtProcessorType - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.BattleChatCommandExtProcessorType._member_type_ (Runtime class dictionary)
- last_stand_common.last_stand_constants.UNIT_MGR_FLAGS - **INHERITS** -> UnitBase.UNIT_MGR_FLAGS (Runtime class __bases__)
- last_stand_common.last_stand_constants.UNIT_MGR_FLAGS - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand_common.last_stand_constants.LSBuffSequenceVisibilityMode - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- last_stand_common.last_stand_constants.LSBuffSequenceVisibilityMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.LSBuffSequenceVisibilityMode._member_type_ (Runtime class dictionary)
- last_stand_common.last_stand_constants.QUEUE_TYPE - **INHERITS** -> constants.QUEUE_TYPE (Runtime class __bases__)
- last_stand_common.last_stand_constants.QUEUE_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand_common.last_stand_constants.MarkerType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand_common.last_stand_constants.MarkerType - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.MarkerType._member_type_ (Runtime class dictionary)
- last_stand_common.last_stand_constants.MarkerType - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.MarkerType.getEnumValueByName (Runtime class dictionary)
- last_stand_common.last_stand_constants.ARENA_BONUS_TYPE_CAPS - **INHERITS** -> arena_bonus_type_caps.ARENA_BONUS_TYPE_CAPS (Runtime class __bases__)
- last_stand_common.last_stand_constants.ARENA_BONUS_TYPE_CAPS - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand_common.last_stand_constants.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.ARENA_BONUS_TYPE_CAPS._const_type (Runtime class dictionary)
- last_stand_common.last_stand_constants.LSRepairReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.LSMarkersType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.CLIENT_UNIT_CMD - **INHERITS** -> UnitBase.CLIENT_UNIT_CMD (Runtime class __bases__)
- last_stand_common.last_stand_constants.CLIENT_UNIT_CMD - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand_common.last_stand_constants.BET - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.BET.packCrits (Runtime class dictionary)
- last_stand_common.last_stand_constants.BET - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.BET.packDamage (Runtime class dictionary)
- last_stand_common.last_stand_constants.BET - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.BET.unpackEntityDamage (Runtime class dictionary)
- last_stand_common.last_stand_constants.BET - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.BET.unpackCrits (Runtime class dictionary)
- last_stand_common.last_stand_constants.BET - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.BET.unpackAttackReason (Runtime class dictionary)
- last_stand_common.last_stand_constants.BET - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.BET.unpackVisibility (Runtime class dictionary)
- last_stand_common.last_stand_constants.BET - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.BET.unpackDamage (Runtime class dictionary)
- last_stand_common.last_stand_constants.BET - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.BET.packVisibility (Runtime class dictionary)
- last_stand_common.last_stand_constants.ARENA_BONUS_TYPE - **INHERITS** -> constants.ARENA_BONUS_TYPE (Runtime class __bases__)
- last_stand_common.last_stand_constants.ARENA_BONUS_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand_common.last_stand_constants.LSMarkerComponentNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.DifficultyMissionsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.BOOSTER_FACTOR_OPERATIONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants - **IMPORTS** -> last_stand_common.battle_results.ls_results (Runtime module namespace reference)
- last_stand_common.last_stand_constants.ShopSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants - **IMPORTS** -> UnitBase (Runtime module namespace reference)
- last_stand_common.last_stand_constants.ArtefactTypeOpen - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.DifficultyLevelToken - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.MsgDataCacheKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.DamageResistanceReason - **INHERITS** -> constants.DamageResistanceReason (Runtime class __bases__)
- last_stand_common.last_stand_constants.DamageResistanceReason - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand_common.last_stand_constants - **IMPORTS** -> enum (Runtime module namespace reference)
- last_stand_common.last_stand_constants.ROSTER_TYPE - **INHERITS** -> UnitBase.ROSTER_TYPE (Runtime class __bases__)
- last_stand_common.last_stand_constants.ROSTER_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand_common.last_stand_constants.LS_BATTLE_CHAT_COMMANDS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.PREBATTLE_TYPE - **INHERITS** -> constants.PREBATTLE_TYPE (Runtime class __bases__)
- last_stand_common.last_stand_constants.PREBATTLE_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand_common.last_stand_constants.ConstInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.ConstInjector - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.ConstInjector._isEligible (Runtime class dictionary)
- last_stand_common.last_stand_constants.ConstInjector - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.ConstInjector.inject (Runtime class dictionary)
- last_stand_common.last_stand_constants.ConstInjector - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_modeSelectorItemsClass (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_platoonLayouts (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerMessengerServerFormatters (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerClientAdvancedChatComponent (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_battleEntry (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerBattleResultsConfig (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerClientViewsForMonitoring (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._server_invitationSquadExtraHandler (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerClient (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerVehicleViewStates (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_gfNotifications (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerProviderBattleQueue (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_customizationHangarDisabled (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerBattleEntry (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_sharedControllersRepository (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerDynamicObjectCache (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerClientTokenQuestsSubFormatters (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerSettingsWindow (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_prbEntityClass (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerCell (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerClientReplay (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_advancedChatComponent (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_battleChannelController (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_prebattleCtrlMode (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerGameControllers (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._rosterClass (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._server_unitAssemblerImpl (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerQueueCtrlMatchmakerStatsName (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_ammunitionSetupViews (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_bannerEntryPointLUIRule (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_hangarDynamicGuiProvider (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_controlModes (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerMessengerClientFormatters (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_dynamicViewsForMonitoring (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerScaleformRequiredLibraries (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerLimitedUITokens (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerClientLootBoxAutoOpenSubFormatters (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerClientSeasonType (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_selectorColumn (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerClientDynamicViewsForMonitoring (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerClientPlatoon (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._battleMgrConfig (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_LobbyContextMenuOptions (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_viewsForMonitoring (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_modeHiddenVehiclesCriteria (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_providerBattleQueue (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerBaseSeasonManager (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerGuiType (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerClientVehicleTags (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerVseBattleResultsParser (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_attackReasonToCode (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerLobbyContextMenuOptions (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerBattleResultSysMsgType (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_awardControllerHandlers (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerVehicleTags (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerWinnerProcessor (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerClientBattleResultReusabled (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerBattleResultsEntryState (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerClientEquipmentItems (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_notificationActionHandlers (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_platoonSearchViewClass (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._server_unitChecker (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerClientSquadFinder (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerBannerEntryPointValidatorMethod (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_bonusTokens (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_equipmentItemsTooltipMovies (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerClientAwardControllerHandlers (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_hangarPresetsReader (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerCommon (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_guiItemsCacheInvalidators (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_messengerClientFormatters (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._server_unitMethodRoles (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_battleResultsEntryState (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._server_unitCmdHandlers (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._server_unitAssemblerImplToQueue (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_prbEntryPointClass (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._server_unitConnector (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_lootBoxAutoOpenSubFormatters (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerPrbTypeForWotPlusAssistant (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerSquadTypes (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_battleControllersRepository (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_hangarEventBannerType (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerDisplayedClassTagGetter (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_limitedUITokensInfos (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerBattleChannelController (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_unitMembersOrderKey (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_ammunitionPanelViews (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_arenaDescrClass (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._server_unitAssemblerImplToChecker (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_gameControllers (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_lobbyRequiredLibraries (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_bannerEntryPointValidatorMethod (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_platoonViewClass (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_platoonWelcomeViewClass (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerNonReplayMode (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerBase (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_battleResultsReusables (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerClientNotificationHandlers (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_arenaInfoKeys (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerCustomizationHangarDecorator (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerClientUserMissionPlugins (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerBaseUnit (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerAmmunitionPanelViews (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_seasonControllerHandler (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerAmmunitionSetupViews (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_prbSquadEntryPointClass (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerClientSquadSelector (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_battleRequiredLibraries (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_userMissionPlugins (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_DynamicObjectCacheClass (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerClientGamefaceNotifications (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerHangarEventBanner (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_squadFinderClass (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerSharedControllersRepository (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerLowPriorityWulfWindows (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerGuiItemsCacheInvalidators (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerClientArenaInfoKeys (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerSystemMessagesTypes (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_selectorItemsCreator (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_prbSquadEntityClass (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_canSelectPrbEntity (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerClientSelector (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerBaseSeasonType (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_selectorSquadItemsCreator (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_equipmentItems (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerBannerEntryPointLUIRule (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_equipmentTriggers (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_readyVehicleCheckers (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerAutoMaintenanceSysMsgType (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_battleResultStatsCtrlClass (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerDevReplayMode (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_vehicleViewStates (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerClientBonusTokens (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerClientHangarPresets (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_lowPriorityWulfWindows (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_messengerServerFormatters (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerAttackReasonToCode (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._server_canCreateUnitMgr (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_displayedClassTagGetter (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerControlModes (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.AbstractBattleMode._client_tokenQuestsSubFormatters (Runtime property descriptor)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerBattleControllersRepository (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerFairplayVehicleBattleStats (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerClientSystemMessagesTypes (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerPrebattleCtrlMode (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerClientBattleResultsCtrl (Runtime class dictionary)
- last_stand_common.last_stand_constants.AbstractBattleMode - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.AbstractBattleMode.registerClientEquipmentTriggers (Runtime class dictionary)
- last_stand_common.last_stand_constants - **IMPORTS** -> constants (Runtime module namespace reference)
- last_stand_common.last_stand_constants.INVITATION_TYPE - **INHERITS** -> constants.INVITATION_TYPE (Runtime class __bases__)
- last_stand_common.last_stand_constants.INVITATION_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand_common.last_stand_constants.ExtBattleChatCommand - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- last_stand_common.last_stand_constants.ExtBattleChatCommand - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.ExtBattleChatCommand.msgText (Runtime property descriptor)
- last_stand_common.last_stand_constants.ExtBattleChatCommand - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.ExtBattleChatCommand._make (Runtime class dictionary)
- last_stand_common.last_stand_constants.ExtBattleChatCommand - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.ExtBattleChatCommand.soundNotificationReply (Runtime property descriptor)
- last_stand_common.last_stand_constants.ExtBattleChatCommand - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.ExtBattleChatCommand.processorType (Runtime property descriptor)
- last_stand_common.last_stand_constants.ExtBattleChatCommand - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.ExtBattleChatCommand._asdict (Runtime class dictionary)
- last_stand_common.last_stand_constants.ExtBattleChatCommand - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.ExtBattleChatCommand.cooldownPeriod (Runtime property descriptor)
- last_stand_common.last_stand_constants.ExtBattleChatCommand - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.ExtBattleChatCommand.soundNotification (Runtime property descriptor)
- last_stand_common.last_stand_constants.ExtBattleChatCommand - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.ExtBattleChatCommand.senderVehMarker (Runtime property descriptor)
- last_stand_common.last_stand_constants.ExtBattleChatCommand - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.ExtBattleChatCommand.name (Runtime property descriptor)
- last_stand_common.last_stand_constants.ExtBattleChatCommand - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.ExtBattleChatCommand._replace (Runtime class dictionary)
- last_stand_common.last_stand_constants.ExtBattleChatCommand - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.ExtBattleChatCommand.msgOnMarker (Runtime property descriptor)
- last_stand_common.last_stand_constants.ExtBattleChatCommand - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.ExtBattleChatCommand.vehMarker (Runtime property descriptor)
- last_stand_common.last_stand_constants.ExtBattleChatCommand - **DECLARES_PROPERTY** -> last_stand_common.last_stand_constants.ExtBattleChatCommand.markerType (Runtime property descriptor)
- last_stand_common.last_stand_constants.ProgressPointsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.LS_CHAT_CHANNELS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.StoryPointsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.ATTACK_REASON - **INHERITS** -> constants.ATTACK_REASON (Runtime class __bases__)
- last_stand_common.last_stand_constants.ATTACK_REASON - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand_common.last_stand_constants.ATTACK_REASON - **DECLARES_METHOD** -> last_stand_common.last_stand_constants.ATTACK_REASON._const_type (Runtime class dictionary)
- last_stand_common.last_stand_constants.BOOSTER_FACTOR_NAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.ArtefactsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.DailyMissionsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.LSSoulsChangeReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand_common.last_stand_constants.ARENA_GUI_TYPE - **INHERITS** -> constants.ARENA_GUI_TYPE (Runtime class __bases__)
- last_stand_common.last_stand_constants.ARENA_GUI_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand_common.last_stand_constants - **IMPORTS** -> arena_bonus_type_caps (Runtime module namespace reference)