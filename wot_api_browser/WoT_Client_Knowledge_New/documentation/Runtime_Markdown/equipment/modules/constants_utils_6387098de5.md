# constants_utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/constants_utils
- **Objects:** 220
- **Updated:** 2026-12-02 10:58:49

## Objects

### constants_utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/constants_utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 94, 
  "attribute_names": [
    "ARENA_BONUS_MASK", 
    "ARENA_BONUS_TYPE", 
    "ARENA_BONUS_TYPE_IDS", 
    "ARENA_BONUS_TYPE_NAMES", 
    "ARENA_BONUS_TYPE_TO_QUEUE_TYPE", 
    "ARENA_GUI_TYPE", 
    "ARENA_GUI_TYPE_LABEL", 
    "ATTACK_REASONS", 
    "ATTACK_REASON_INDICES", 
    "AbstractBattleMode", 
    "BATTLE_EVENT_TYPE", 
    "BATTLE_MODE_VEHICLE_TAGS", 
    "CMD_NAMES", 
    "ConstInjector", 
    "ConstInjectorMeta", 
    "DAMAGE_INFO_CODES", 
    "DAMAGE_INFO_CODES_PER_ATTACK_REASON", 
    "DAMAGE_INFO_INDICES", 
    "INBATTLE_CONFIGS", 
    "INVITATION_TYPE", 
    "IS_CELLAPP", 
    "IS_CLIENT", 
    "IS_DEVELOPMENT", 
    "LOG_DEBUG", 
    "PREBATTLE_TYPE", 
    "PREBATTLE_TYPE_BY_UNIT_MGR_ROSTER", 
    "PREBATTLE_TYPE_BY_UNIT_MGR_ROSTER_EXT", 
    "PREBATTLE_TYPE_NAMES", 
    "PREBATTLE_TYPE_TO_UNIT_ASSEMBLER", 
    "QUEUE_TYPE", 
    "QUEUE_TYPE_BY_UNIT_MGR_ROSTER", 
    "QUEUE_TYPE_IDS", 
    "QUEUE_TYPE_NAMES", 
    "ROSTER_TYPE", 
    "ROSTER_TYPE_TO_CLASS", 
    "SEASON_NAME_BY_TYPE", 
    "SEASON_TYPE_BY_NAME", 
    "SoftException", 
    "UNIT_ASSEMBLER_IMPL_IDS", 
    "UNIT_ASSEMBLER_IMPL_NAMES", 
    "UNIT_ASSEMBLER_IMPL_TO_CONFIG", 
    "UNIT_ERROR", 
    "UNIT_MGR_FLAGS_TO_INVITATION_TYPE", 
    "UNIT_MGR_FLAGS_TO_PREBATTLE_TYPE", 
    "UNIT_MGR_FLAGS_TO_UNIT_MGR_ENTITY_NAME", 
    "VEHICLE_TAGS_GROUP_BY_UNIT_MGR_FLAGS", 
    "absolute_import", 
    "addArenaBonusCapsFromExtension", 
    "addArenaBonusTypeToQueueType", 
    "addArenaBonusTypesFromExtension", 
    "addArenaGuiTypesFromExtension", 
    "addAttackReasonTypesFromExtension", 
    "addBattleChatCommands", 
    "addBattleEventTypesFromExtension", 
    "addBattleProgressCategory", 
    "addBattleResultsConfig", 
    "addBonusMerger", 
    "addBonusReaders", 
    "addClientUnitCmd", 
    "addDamageInfoCodes", 
    "addDamageResistanceReasonsFromExtension", 
    "addInvitationTypeFromArenaBonusTypeMapping", 
    "addInvitationTypes", 
    "addItemInventoryCheckers", 
    "addPrbTypeByUnitMgrRoster", 
    "addPrbTypeByUnitMgrRosterExt", 
    "addPrebattleTypesFromExtension", 
    "addQuestBonusTypes", 
    "addQueueTypeByUnitMgrRoster", 
    "addQueueTypesFromExtension", 
    "addRosterTypeToClass", 
    "addRosterTypes", 
    "addUnitMgrFlagToInvitationType", 
    "addUnitMgrFlagToPrbType", 
    "addUnitMgrFlagsToUnitMgrEntityName", 
    "addVehicleTags", 
    "arena_bonus_type_caps", 
    "constants", 
    "getUsedInReplaysConfigKeys", 
    "initCommonTypes", 
    "initSquadAssemblerCommonTypes", 
    "initSquadCommonTypes", 
    "long", 
    "types", 
    "typing", 
    "viewitems", 
    "viewvalues", 
    "with_metaclass"
  ]
}

### constants_utils.ARENA_BONUS_MASK

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ANY", 
    "TYPE_BITS", 
    "exclude", 
    "mask", 
    "reInit"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic

### constants_utils.ARENA_BONUS_MASK.exclude

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.ARENA_BONUS_MASK"
}

**Additional Topics:** Battle Logic

### constants_utils.ARENA_BONUS_MASK.mask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.ARENA_BONUS_MASK"
}

**Additional Topics:** Battle Logic

### constants_utils.ARENA_BONUS_MASK.reInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.ARENA_BONUS_MASK"
}

**Additional Topics:** Battle Logic

### constants_utils.ARENA_BONUS_TYPE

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

### constants_utils.ARENA_GUI_TYPE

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

### constants_utils.ARENA_GUI_TYPE_LABEL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "LABELS"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic

### constants_utils.AbstractBattleMode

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

### constants_utils.AbstractBattleMode._battleMgrConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Resources and Configuration

### constants_utils.AbstractBattleMode._client_DynamicObjectCacheClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._client_LobbyContextMenuOptions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Localization and Text

### constants_utils.AbstractBattleMode._client_advancedChatComponent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### constants_utils.AbstractBattleMode._client_ammunitionPanelViews

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._client_ammunitionSetupViews

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### constants_utils.AbstractBattleMode._client_arenaDescrClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### constants_utils.AbstractBattleMode._client_arenaInfoKeys

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### constants_utils.AbstractBattleMode._client_attackReasonToCode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._client_awardControllerHandlers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### constants_utils.AbstractBattleMode._client_bannerEntryPointLUIRule

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._client_bannerEntryPointValidatorMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._client_battleChannelController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### constants_utils.AbstractBattleMode._client_battleControllersRepository

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Entities and Components

### constants_utils.AbstractBattleMode._client_battleEntry

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._client_battleRequiredLibraries

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._client_battleResultStatsCtrlClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._client_battleResultsEntryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._client_battleResultsReusables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._client_bonusTokens

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._client_canSelectPrbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, BigWorld Engine, Client-Server Communication, Entities and Components

### constants_utils.AbstractBattleMode._client_controlModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._client_customizationHangarDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Hangar and Garage, Battle Logic, Client-Server Communication, Vehicle Customization

### constants_utils.AbstractBattleMode._client_displayedClassTagGetter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._client_dynamicViewsForMonitoring

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### constants_utils.AbstractBattleMode._client_equipmentItems

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._client_equipmentItemsTooltipMovies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._client_equipmentTriggers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._client_gameControllers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### constants_utils.AbstractBattleMode._client_gfNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Social Features and Communication

### constants_utils.AbstractBattleMode._client_guiItemsCacheInvalidators

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._client_hangarDynamicGuiProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Hangar and Garage

### constants_utils.AbstractBattleMode._client_hangarEventBannerType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Events and Handlers

### constants_utils.AbstractBattleMode._client_hangarPresetsReader

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Hangar and Garage

### constants_utils.AbstractBattleMode._client_limitedUITokensInfos

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._client_lobbyRequiredLibraries

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._client_lootBoxAutoOpenSubFormatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._client_lowPriorityWulfWindows

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### constants_utils.AbstractBattleMode._client_messengerClientFormatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Social Features and Communication

### constants_utils.AbstractBattleMode._client_messengerServerFormatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Battle Logic, Social Features and Communication

### constants_utils.AbstractBattleMode._client_modeHiddenVehiclesCriteria

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Vehicles

### constants_utils.AbstractBattleMode._client_modeSelectorItemsClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._client_notificationActionHandlers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Events and Handlers

### constants_utils.AbstractBattleMode._client_platoonLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._client_platoonSearchViewClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### constants_utils.AbstractBattleMode._client_platoonViewClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### constants_utils.AbstractBattleMode._client_platoonWelcomeViewClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### constants_utils.AbstractBattleMode._client_prbEntityClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, BigWorld Engine, Client-Server Communication, Entities and Components

### constants_utils.AbstractBattleMode._client_prbEntryPointClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._client_prbSquadEntityClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, BigWorld Engine, Client-Server Communication, Entities and Components

### constants_utils.AbstractBattleMode._client_prbSquadEntryPointClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._client_prebattleCtrlMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._client_providerBattleQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Matchmaker and Matchmaking

### constants_utils.AbstractBattleMode._client_readyVehicleCheckers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Vehicles

### constants_utils.AbstractBattleMode._client_seasonControllerHandler

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### constants_utils.AbstractBattleMode._client_selectorColumn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._client_selectorItemsCreator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._client_selectorSquadItemsCreator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._client_sharedControllersRepository

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### constants_utils.AbstractBattleMode._client_squadFinderClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._client_tokenQuestsSubFormatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Missions and Objectives

### constants_utils.AbstractBattleMode._client_unitMembersOrderKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._client_userMissionPlugins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Missions and Objectives

### constants_utils.AbstractBattleMode._client_vehicleViewStates

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### constants_utils.AbstractBattleMode._client_viewsForMonitoring

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### constants_utils.AbstractBattleMode._rosterClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Matchmaker and Matchmaking

### constants_utils.AbstractBattleMode._server_canCreateUnitMgr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._server_invitationSquadExtraHandler

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Events and Handlers

### constants_utils.AbstractBattleMode._server_unitAssemblerImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._server_unitAssemblerImplToChecker

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._server_unitAssemblerImplToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Matchmaker and Matchmaking

### constants_utils.AbstractBattleMode._server_unitChecker

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._server_unitCmdHandlers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Events and Handlers

### constants_utils.AbstractBattleMode._server_unitConnector

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode._server_unitMethodRoles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode.registerAmmunitionPanelViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Battle Logic

### constants_utils.AbstractBattleMode.registerAmmunitionSetupViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, User Interface

### constants_utils.AbstractBattleMode.registerAttackReasonToCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### constants_utils.AbstractBattleMode.registerAutoMaintenanceSysMsgType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### constants_utils.AbstractBattleMode.registerBannerEntryPointLUIRule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### constants_utils.AbstractBattleMode.registerBannerEntryPointValidatorMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### constants_utils.AbstractBattleMode.registerBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### constants_utils.AbstractBattleMode.registerBaseSeasonManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### constants_utils.AbstractBattleMode.registerBaseSeasonType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extConstants)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### constants_utils.AbstractBattleMode.registerBaseUnit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### constants_utils.AbstractBattleMode.registerBattleChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components

### constants_utils.AbstractBattleMode.registerBattleControllersRepository

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components

### constants_utils.AbstractBattleMode.registerBattleEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### constants_utils.AbstractBattleMode.registerBattleResultSysMsgType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### constants_utils.AbstractBattleMode.registerBattleResultsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Resources and Configuration

### constants_utils.AbstractBattleMode.registerBattleResultsEntryState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### constants_utils.AbstractBattleMode.registerCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### constants_utils.AbstractBattleMode.registerClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode.registerClientAdvancedChatComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### constants_utils.AbstractBattleMode.registerClientArenaInfoKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### constants_utils.AbstractBattleMode.registerClientAwardControllerHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Entities and Components

### constants_utils.AbstractBattleMode.registerClientBattleResultReusabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode.registerClientBattleResultsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode.registerClientBonusTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode.registerClientDynamicViewsForMonitoring

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### constants_utils.AbstractBattleMode.registerClientEquipmentItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode.registerClientEquipmentTriggers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode.registerClientGamefaceNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Social Features and Communication

### constants_utils.AbstractBattleMode.registerClientHangarPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Hangar and Garage

### constants_utils.AbstractBattleMode.registerClientLootBoxAutoOpenSubFormatters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode.registerClientNotificationHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Events and Handlers

### constants_utils.AbstractBattleMode.registerClientPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode.registerClientReplay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Replays and Battle Recording

### constants_utils.AbstractBattleMode.registerClientSeasonType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extConstants)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode.registerClientSelector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode.registerClientSquadFinder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode.registerClientSquadSelector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication

### constants_utils.AbstractBattleMode.registerClientSystemMessagesTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Platform and System Integration

### constants_utils.AbstractBattleMode.registerClientTokenQuestsSubFormatters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Missions and Objectives

### constants_utils.AbstractBattleMode.registerClientUserMissionPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Missions and Objectives

### constants_utils.AbstractBattleMode.registerClientVehicleTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extConstants)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Vehicles

### constants_utils.AbstractBattleMode.registerClientViewsForMonitoring

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, User Interface

### constants_utils.AbstractBattleMode.registerCommon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### constants_utils.AbstractBattleMode.registerControlModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### constants_utils.AbstractBattleMode.registerCustomizationHangarDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Hangar and Garage, Battle Logic, Vehicle Customization

### constants_utils.AbstractBattleMode.registerDevReplayMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Replays and Battle Recording

### constants_utils.AbstractBattleMode.registerDisplayedClassTagGetter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### constants_utils.AbstractBattleMode.registerDynamicObjectCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### constants_utils.AbstractBattleMode.registerFairplayVehicleBattleStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Vehicles

### constants_utils.AbstractBattleMode.registerGameControllers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components

### constants_utils.AbstractBattleMode.registerGuiItemsCacheInvalidators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### constants_utils.AbstractBattleMode.registerGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### constants_utils.AbstractBattleMode.registerHangarEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Events and Handlers, Hangar and Garage

### constants_utils.AbstractBattleMode.registerLimitedUITokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### constants_utils.AbstractBattleMode.registerLobbyContextMenuOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Localization and Text

### constants_utils.AbstractBattleMode.registerLowPriorityWulfWindows

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, User Interface, Platform and System Integration

### constants_utils.AbstractBattleMode.registerMessengerClientFormatters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extGuiConstants)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Social Features and Communication

### constants_utils.AbstractBattleMode.registerMessengerServerFormatters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Client-Server Communication, Social Features and Communication

### constants_utils.AbstractBattleMode.registerNonReplayMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Replays and Battle Recording

### constants_utils.AbstractBattleMode.registerPrbTypeForWotPlusAssistant

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadoutType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### constants_utils.AbstractBattleMode.registerPrebattleCtrlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### constants_utils.AbstractBattleMode.registerProviderBattleQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Matchmaker and Matchmaking

### constants_utils.AbstractBattleMode.registerQueueCtrlMatchmakerStatsName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matchmakerStatsSectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Matchmaker and Matchmaking, Battle Logic

### constants_utils.AbstractBattleMode.registerScaleformRequiredLibraries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, User Interface

### constants_utils.AbstractBattleMode.registerSettingsWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, User Interface, Resources and Configuration

### constants_utils.AbstractBattleMode.registerSharedControllersRepository

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Entities and Components

### constants_utils.AbstractBattleMode.registerSquadTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### constants_utils.AbstractBattleMode.registerSystemMessagesTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Platform and System Integration

### constants_utils.AbstractBattleMode.registerVehicleTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Vehicles

### constants_utils.AbstractBattleMode.registerVehicleViewStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, User Interface, Vehicles

### constants_utils.AbstractBattleMode.registerVseBattleResultsParser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic

### constants_utils.AbstractBattleMode.registerWinnerProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.AbstractBattleMode"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Platform and System Integration

### constants_utils.BATTLE_EVENT_TYPE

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

**Additional Topics:** Battle Logic, Events and Handlers

### constants_utils.BATTLE_EVENT_TYPE.packCrits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Battle Logic, Events and Handlers

### constants_utils.BATTLE_EVENT_TYPE.packDamage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Events and Handlers

### constants_utils.BATTLE_EVENT_TYPE.packVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isVisible, isDirect, isRoleAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Events and Handlers

### constants_utils.BATTLE_EVENT_TYPE.unpackAttackReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Battle Logic, Events and Handlers

### constants_utils.BATTLE_EVENT_TYPE.unpackCrits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedCrits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Battle Logic, Events and Handlers

### constants_utils.BATTLE_EVENT_TYPE.unpackDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Events and Handlers

### constants_utils.BATTLE_EVENT_TYPE.unpackEntityDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedDamage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Damage and Destruction, Entities and Components

### constants_utils.BATTLE_EVENT_TYPE.unpackVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packedVisibility)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.BATTLE_EVENT_TYPE"
}

**Additional Topics:** Battle Logic, Detection and Visibility, Events and Handlers

### constants_utils.ConstInjector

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

### constants_utils.ConstInjector._isEligible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.ConstInjector"
}

### constants_utils.ConstInjector.getExtraAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.ConstInjector"
}

**Additional Topics:** Localization and Text

### constants_utils.ConstInjector.inject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.ConstInjector"
}

### constants_utils.ConstInjectorMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.type"
  ]
}

### constants_utils.INVITATION_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "EPIC", 
    "EVENT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "INVITATION_TYPE_FROM_ARENA_BONUS_TYPE_MAPPING", 
    "LAST_STAND", 
    "MAPBOX", 
    "RANGE", 
    "SQUAD", 
    "TYPES_WITH_EXTRA_DATA", 
    "invitationTypeFromArenaBonusType"
  ], 
  "bases": []
}

### constants_utils.INVITATION_TYPE.invitationTypeFromArenaBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.INVITATION_TYPE"
}

**Additional Topics:** Battle Logic

### constants_utils.IS_CELLAPP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** BigWorld Engine

### constants_utils.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication

### constants_utils.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### constants_utils.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### constants_utils.PREBATTLE_TYPE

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

### constants_utils.QUEUE_TYPE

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

### constants_utils.ROSTER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_ROYALE_ROSTER", 
    "COMP7_LIGHT_ROSTER", 
    "COMP7_ROSTER", 
    "EPIC_ROSTER", 
    "EVENT_ROSTER", 
    "FALLOUT_CLASSIC_ROSTER", 
    "FALLOUT_MULTITEAM_ROSTER", 
    "FUN_RANDOM_ROSTER", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX_ROSTER", 
    "SPEC_ROSTER", 
    "SQUAD_ROSTER", 
    "STRONGHOLD_ROSTER", 
    "TOURNAMENT_ROSTER", 
    "UNIT_ROSTER", 
    "_MASK"
  ], 
  "bases": []
}

**Additional Topics:** Matchmaker and Matchmaking

### constants_utils.SoftException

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

**Additional Topics:** Logging and Diagnostics

### constants_utils.UNIT_ERROR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 116, 
  "attribute_names": [
    "ACCOUNT_BANNED", 
    "ACCOUNT_RESTORED", 
    "ADD_MEMBER_FAIL", 
    "ADD_PLAYER_FAIL", 
    "ALREADY_INVITED", 
    "ALREADY_IN_SLOT", 
    "ALREADY_JOINED_UNIT", 
    "ASSIGN_MEMBER_FAIL", 
    "ASYNC_CALL_FAILED", 
    "BAD_ACCOUNT_TYPE", 
    "BAD_ARENA_BONUS_TYPE", 
    "BAD_CLAN", 
    "BAD_DIVISION", 
    "BAD_FALLOUT_TYPE", 
    "BAD_JOINING_ACC", 
    "BAD_PARAMS", 
    "BAD_POINTS_SUM", 
    "BAD_ROSTER_PACK", 
    "BAD_SLOT_IDX", 
    "BAD_VEHICLES_SET", 
    "BAD_VEHICLE_LEVEL", 
    "BAD_VEHICLE_TYPE", 
    "BAD_WGSH_CMD", 
    "CANNOT_LEAD", 
    "CANT_CHANGE_DIVISION", 
    "CANT_FIND_UNIT_MGR", 
    "CANT_INVITE", 
    "CANT_PICK_LEADER", 
    "CLAN_CHANGED", 
    "COMP7_QUALIFICATION", 
    "COOLDOWN", 
    "EXPIRED_PLAY_LIMITS", 
    "EXPIRED_PLAY_LIMITS_TO_COMMANDER", 
    "EXTERNAL_UNIT_NOT_ENABLED", 
    "FAIL_EXT_ACCOUNT_CALL", 
    "FAIL_EXT_BATTLE_MGR_CALL", 
    "FAIL_EXT_UNIT_MGR_CALL", 
    "FAIL_EXT_UNIT_QUEUE_CALL", 
    "FAIL_EXT_UNIT_QUEUE_START", 
    "FAIL_UNIT_METHOD", 
    "FORT_BATTLE_END", 
    "GET_READY_VEHICLE_FAIL", 
    "GET_VEHICLE_FAIL", 
    "HAS_IN_ARENA_MEMBERS", 
    "INSUFFICIENT_ROLE", 
    "INVALID_ACCOUNT", 
    "INVITE_REMOVED", 
    "JOIN_CTX_LOCK", 
    "KICKED_CANDIDATE", 
    "KICKED_PLAYER", 
    "KICKED_PLAYER_TO_JOIN_ASSEMBLED_UNIT", 
    "KICKED_SEARCH_ONLY_PLAYER", 
    "LEGIONARIES_FORBIDDEN", 
    "MODE_OFFLINE", 
    "NOT_IDLE", 
    "NOT_INVITED", 
    "NOT_IN_QUEUE", 
    "NOT_IN_SEARCH", 
    "NOT_READY", 
    "NO_ACCOUNT", 
    "NO_ARENA_VEHICLES", 
    "NO_AVAILABLE_SLOTS", 
    "NO_CLAN_MEMBERS", 
    "NO_PLAYER", 
    "NO_UNIT", 
    "NO_UNIT_ASSEMBLER", 
    "NO_UNIT_MGR", 
    "NO_VEHICLES", 
    "OFFLINE_PLAYER", 
    "OFF_SEASON", 
    "OK", 
    "PLAYER_IGNORED", 
    "PLAYER_READY", 
    "PREV_RATED_BATTLE_IN_PROGRESS", 
    "REMOVED_PLAYER", 
    "REMOVE_PLAYER_FAIL", 
    "RESTRICT_INVITED", 
    "RESTRICT_LEGIONARIES", 
    "SET_MEMBER_READY_FAIL", 
    "SLOT_NOT_CLOSED", 
    "SLOT_OCCUPIED", 
    "SLOT_RESERVED", 
    "SORTIES_FORBIDDEN", 
    "SPEC_BATTLE_END", 
    "TIMEOUT", 
    "TOO_FEW_POINTS", 
    "TOO_FEW_VEHICLES", 
    "TOO_FEW_VEHICLE_TYPE", 
    "TOO_MANY_CLOSED_SLOTS", 
    "TOO_MANY_LEGIONARIES", 
    "TOO_MANY_ROSTERS", 
    "TOO_MANY_VEHICLES", 
    "TOO_MANY_VEHICLE_TYPE", 
    "UNIT_ADD_FAIL", 
    "UNIT_ASSEMBLER_DISABLED", 
    "UNIT_ASSEMBLER_NO_DATE_RECEIVED", 
    "UNIT_ASSEMBLER_NO_MATCH_POSSIBLE", 
    "UNIT_ASSEMBLER_TIMEOUT", 
    "UNIT_ASSEMBLER_UNIT_NOT_SUPPORTED", 
    "UNIT_BACK_TO_QUEUE", 
    "UNIT_CHANGED_LEADER", 
    "UNIT_DESTROYED", 
    "UNIT_KICKED_FROM_QUEUE", 
    "UNIT_LOCKED_IN_QUEUE", 
    "UNIT_MGR_ENTITY_CREATION_FAIL", 
    "UNIT_NOT_IN_QUEUE", 
    "UNIT_RESTORED", 
    "VEHICLE_MISMATCH", 
    "VEHICLE_NOT_CHOSEN", 
    "WAITING_FOR_JOIN", 
    "WRONG_UNITMGR", 
    "WRONG_UNIT_API", 
    "WRONG_UNIT_REQUISITES", 
    "WRONG_VEHICLE"
  ], 
  "bases": []
}

### constants_utils.addArenaBonusCapsFromExtension

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extArenaBonusCaps, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### constants_utils.addArenaBonusTypeToQueueType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusType, queueType, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Matchmaker and Matchmaking

### constants_utils.addArenaBonusTypesFromExtension

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extArenaBonusType, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### constants_utils.addArenaGuiTypesFromExtension

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extArenaGuiType, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### constants_utils.addAttackReasonTypesFromExtension

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### constants_utils.addBattleChatCommands

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (commands)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Social Features and Communication

### constants_utils.addBattleEventTypesFromExtension

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extBattleEventType, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Events and Handlers

### constants_utils.addBattleProgressCategory

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extBattleProgressCategory, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### constants_utils.addBattleResultsConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, config)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Resources and Configuration

### constants_utils.addBonusMerger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusMergers, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### constants_utils.addBonusReaders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusReaders, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### constants_utils.addClientUnitCmd

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extClientUnitCmd, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### constants_utils.addDamageInfoCodes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (infoCodesPerAttackReason, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction

### constants_utils.addDamageResistanceReasonsFromExtension

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extDmgResistReasonType, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction

### constants_utils.addInvitationTypeFromArenaBonusTypeMapping

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, invitationType, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### constants_utils.addInvitationTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extInvitationType, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### constants_utils.addItemInventoryCheckers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemName, checker, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### constants_utils.addPrbTypeByUnitMgrRoster

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbType, unitMgrFlag, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Matchmaker and Matchmaking

### constants_utils.addPrbTypeByUnitMgrRosterExt

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbType, unitMgrFlag, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Matchmaker and Matchmaking

### constants_utils.addPrebattleTypesFromExtension

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extPrebattleType, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### constants_utils.addQuestBonusTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusNames, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### constants_utils.addQueueTypeByUnitMgrRoster

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueType, rosterType, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Matchmaker and Matchmaking

### constants_utils.addQueueTypesFromExtension

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extQueueType, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Matchmaker and Matchmaking

### constants_utils.addRosterTypeToClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rosterType, rosterClass, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Matchmaker and Matchmaking

### constants_utils.addRosterTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extRosterType, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Matchmaker and Matchmaking

### constants_utils.addUnitMgrFlagToInvitationType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (unitMgrFlag, invType, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### constants_utils.addUnitMgrFlagToPrbType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbType, unitMgrFlag, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### constants_utils.addUnitMgrFlagsToUnitMgrEntityName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (unitMgrFlag, entityName, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components

### constants_utils.addVehicleTags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (unitMgrFlag, requiredTags, forbiddenTags, newTags, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### constants_utils.getUsedInReplaysConfigKeys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Replays and Battle Recording, Resources and Configuration

### constants_utils.initCommonTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extConstants, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### constants_utils.initSquadAssemblerCommonTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extConstants, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### constants_utils.initSquadCommonTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extConstants, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### constants_utils.long

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### constants_utils.long.bit_length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

long.bit_length() -> int or long

Number of bits necessary to represent self in binary.
>>> bin(37L)
'0b100101'
>>> (37L).bit_length()
6

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.long"
}

### constants_utils.long.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "constants_utils.long"
}

### constants_utils.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### constants_utils.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### constants_utils.with_metaclass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (meta, *bases)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

## Relationships

- constants_utils.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> constants_utils.BATTLE_EVENT_TYPE.packCrits (Runtime class dictionary)
- constants_utils.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> constants_utils.BATTLE_EVENT_TYPE.packDamage (Runtime class dictionary)
- constants_utils.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> constants_utils.BATTLE_EVENT_TYPE.unpackEntityDamage (Runtime class dictionary)
- constants_utils.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> constants_utils.BATTLE_EVENT_TYPE.unpackCrits (Runtime class dictionary)
- constants_utils.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> constants_utils.BATTLE_EVENT_TYPE.unpackAttackReason (Runtime class dictionary)
- constants_utils.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> constants_utils.BATTLE_EVENT_TYPE.unpackVisibility (Runtime class dictionary)
- constants_utils.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> constants_utils.BATTLE_EVENT_TYPE.unpackDamage (Runtime class dictionary)
- constants_utils.BATTLE_EVENT_TYPE - **DECLARES_METHOD** -> constants_utils.BATTLE_EVENT_TYPE.packVisibility (Runtime class dictionary)
- constants_utils - **IMPORTS** -> arena_bonus_type_caps (Runtime module namespace reference)
- constants_utils.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- constants_utils.AbstractBattleMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_modeSelectorItemsClass (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_platoonLayouts (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerMessengerServerFormatters (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerClientAdvancedChatComponent (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_battleEntry (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerBattleResultsConfig (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerClientViewsForMonitoring (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._server_invitationSquadExtraHandler (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerClient (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerVehicleViewStates (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_gfNotifications (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerProviderBattleQueue (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_customizationHangarDisabled (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerBattleEntry (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_sharedControllersRepository (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerDynamicObjectCache (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerClientTokenQuestsSubFormatters (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerSettingsWindow (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_prbEntityClass (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerCell (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerClientReplay (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_advancedChatComponent (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_battleChannelController (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_prebattleCtrlMode (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerGameControllers (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._rosterClass (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._server_unitAssemblerImpl (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerQueueCtrlMatchmakerStatsName (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_ammunitionSetupViews (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_bannerEntryPointLUIRule (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_hangarDynamicGuiProvider (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_controlModes (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerMessengerClientFormatters (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_dynamicViewsForMonitoring (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerScaleformRequiredLibraries (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerLimitedUITokens (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerClientLootBoxAutoOpenSubFormatters (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerClientSeasonType (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_selectorColumn (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerClientDynamicViewsForMonitoring (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerClientPlatoon (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._battleMgrConfig (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_LobbyContextMenuOptions (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_viewsForMonitoring (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_modeHiddenVehiclesCriteria (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_providerBattleQueue (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerBaseSeasonManager (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerGuiType (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerClientVehicleTags (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerVseBattleResultsParser (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_attackReasonToCode (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerLobbyContextMenuOptions (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerBattleResultSysMsgType (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_awardControllerHandlers (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerVehicleTags (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerWinnerProcessor (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerClientBattleResultReusabled (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerBattleResultsEntryState (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerClientEquipmentItems (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_notificationActionHandlers (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_platoonSearchViewClass (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._server_unitChecker (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerClientSquadFinder (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerBannerEntryPointValidatorMethod (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_bonusTokens (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_equipmentItemsTooltipMovies (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerClientAwardControllerHandlers (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_hangarPresetsReader (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerCommon (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_guiItemsCacheInvalidators (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_messengerClientFormatters (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._server_unitMethodRoles (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_battleResultsEntryState (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._server_unitCmdHandlers (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._server_unitAssemblerImplToQueue (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_prbEntryPointClass (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._server_unitConnector (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_lootBoxAutoOpenSubFormatters (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerPrbTypeForWotPlusAssistant (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerSquadTypes (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_battleControllersRepository (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_hangarEventBannerType (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerDisplayedClassTagGetter (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_limitedUITokensInfos (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerBattleChannelController (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_unitMembersOrderKey (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_ammunitionPanelViews (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_arenaDescrClass (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._server_unitAssemblerImplToChecker (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_gameControllers (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_lobbyRequiredLibraries (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_bannerEntryPointValidatorMethod (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_platoonViewClass (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_platoonWelcomeViewClass (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerNonReplayMode (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerBase (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_battleResultsReusables (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerClientNotificationHandlers (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_arenaInfoKeys (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerCustomizationHangarDecorator (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerClientUserMissionPlugins (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerBaseUnit (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerAmmunitionPanelViews (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_seasonControllerHandler (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerAmmunitionSetupViews (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_prbSquadEntryPointClass (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerClientSquadSelector (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_battleRequiredLibraries (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_userMissionPlugins (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_DynamicObjectCacheClass (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerClientGamefaceNotifications (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerHangarEventBanner (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_squadFinderClass (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerSharedControllersRepository (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerLowPriorityWulfWindows (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerGuiItemsCacheInvalidators (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerClientArenaInfoKeys (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerSystemMessagesTypes (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_selectorItemsCreator (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_prbSquadEntityClass (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_canSelectPrbEntity (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerClientSelector (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerBaseSeasonType (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_selectorSquadItemsCreator (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_equipmentItems (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerBannerEntryPointLUIRule (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_equipmentTriggers (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_readyVehicleCheckers (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerAutoMaintenanceSysMsgType (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_battleResultStatsCtrlClass (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerDevReplayMode (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_vehicleViewStates (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerClientBonusTokens (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerClientHangarPresets (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_lowPriorityWulfWindows (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_messengerServerFormatters (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerAttackReasonToCode (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._server_canCreateUnitMgr (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_displayedClassTagGetter (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerControlModes (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_PROPERTY** -> constants_utils.AbstractBattleMode._client_tokenQuestsSubFormatters (Runtime property descriptor)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerBattleControllersRepository (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerFairplayVehicleBattleStats (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerClientSystemMessagesTypes (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerPrebattleCtrlMode (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerClientBattleResultsCtrl (Runtime class dictionary)
- constants_utils.AbstractBattleMode - **DECLARES_METHOD** -> constants_utils.AbstractBattleMode.registerClientEquipmentTriggers (Runtime class dictionary)
- constants_utils.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- constants_utils.long - **DECLARES_METHOD** -> constants_utils.long.conjugate (Runtime class dictionary)
- constants_utils.long - **DECLARES_METHOD** -> constants_utils.long.bit_length (Runtime class dictionary)
- constants_utils - **IMPORTS** -> constants (Runtime module namespace reference)
- constants_utils - **IMPORTS** -> typing (Runtime module namespace reference)
- constants_utils.INVITATION_TYPE - **DECLARES_METHOD** -> constants_utils.INVITATION_TYPE.invitationTypeFromArenaBonusType (Runtime class dictionary)
- constants_utils.ARENA_BONUS_MASK - **DECLARES_METHOD** -> constants_utils.ARENA_BONUS_MASK.exclude (Runtime class dictionary)
- constants_utils.ARENA_BONUS_MASK - **DECLARES_METHOD** -> constants_utils.ARENA_BONUS_MASK.reInit (Runtime class dictionary)
- constants_utils.ARENA_BONUS_MASK - **DECLARES_METHOD** -> constants_utils.ARENA_BONUS_MASK.mask (Runtime class dictionary)
- constants_utils.ConstInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- constants_utils.ConstInjector - **DECLARES_METHOD** -> constants_utils.ConstInjector._isEligible (Runtime class dictionary)
- constants_utils.ConstInjector - **DECLARES_METHOD** -> constants_utils.ConstInjector.inject (Runtime class dictionary)
- constants_utils.ConstInjector - **DECLARES_METHOD** -> constants_utils.ConstInjector.getExtraAttrs (Runtime class dictionary)
- constants_utils - **IMPORTS** -> types (Runtime module namespace reference)
- constants_utils.ConstInjectorMeta - **INHERITS** -> __builtin__.type (Runtime class __bases__)