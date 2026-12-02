# story_mode_personality

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode_personality
- **Objects:** 114
- **Updated:** 2026-12-02 11:23:05

## Objects

### story_mode_personality

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode_personality.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_GUI_TYPE", 
    "CTRL_MODE_NAME", 
    "CTRL_TYPE", 
    "ClientEventBattleMode", 
    "ClientOnboardingBattleMode", 
    "ClientStoryModeBattleMode", 
    "HAS_DEV_RESOURCES", 
    "HintScope", 
    "IStoryModeFadingController", 
    "LOG_DEBUG", 
    "OnboardingArcadeControlMode", 
    "OnboardingRepository", 
    "OnboardingSniperControlMode", 
    "R", 
    "SMEntityViewMode", 
    "SMStrategicMapCaseControlMode", 
    "SYS_MESSAGE_TYPE", 
    "StoryModeArcadeControlMode", 
    "StoryModeArcadeMinefieldControlMode", 
    "StoryModeEventBanner", 
    "StoryModeFadingController", 
    "StoryModeNewbieBanner", 
    "StoryModeRepository", 
    "StoryModeSharedRepository", 
    "StoryModeSniperControlMode", 
    "absolute_import", 
    "account_settings", 
    "battle_constant", 
    "battle_hints_overlap_controller", 
    "battle_mode", 
    "equipment_ctrl", 
    "equipments_items", 
    "fini", 
    "g_overrideScaleFormViewsConfig", 
    "getDisplayedClassTag", 
    "getSchemaManager", 
    "init", 
    "initGuiTypes", 
    "initScaleformGuiTypes", 
    "missionsSchema", 
    "observers", 
    "preInit", 
    "quotumsSchema", 
    "registerScaleformBattlePackages", 
    "registerScaleformLobbyPackages", 
    "settingsSchema", 
    "sm_client_settings", 
    "start", 
    "story_mode_constants", 
    "story_mode_gui_constants"
  ]
}

**Additional Topics:** Equipment and Consumables

### story_mode_personality.ARENA_BONUS_TYPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### story_mode_personality.ARENA_GUI_TYPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### story_mode_personality.CTRL_MODE_NAME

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

**Additional Topics:** Equipment and Consumables

### story_mode_personality.CTRL_TYPE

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

**Additional Topics:** Equipment and Consumables

### story_mode_personality.ClientEventBattleMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_CLIENT_BANNER_ENTRY_POINT_ALIAS", 
    "_client_bannerEntryPointValidatorMethod", 
    "_client_hangarEventBannerType"
  ], 
  "bases": [
    "story_mode_personality.ClientStoryModeBattleMode"
  ]
}

### story_mode_personality.ClientEventBattleMode._client_bannerEntryPointValidatorMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientEventBattleMode"
}

### story_mode_personality.ClientEventBattleMode._client_hangarEventBannerType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientEventBattleMode"
}

### story_mode_personality.ClientOnboardingBattleMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ARENA_BONUS_TYPE", 
    "_ARENA_GUI_TYPE", 
    "_CLIENT_BATTLE_PAGE", 
    "_client_battleControllersRepository", 
    "_client_controlModes", 
    "_client_lobbyRequiredLibraries"
  ], 
  "bases": [
    "story_mode_personality.ClientStoryModeBattleMode"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### story_mode_personality.ClientOnboardingBattleMode._client_battleControllersRepository

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientOnboardingBattleMode"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### story_mode_personality.ClientOnboardingBattleMode._client_controlModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientOnboardingBattleMode"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### story_mode_personality.ClientOnboardingBattleMode._client_lobbyRequiredLibraries

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientOnboardingBattleMode"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### story_mode_personality.ClientStoryModeBattleMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_CLIENT_BANNER_ENTRY_POINT_ALIAS", 
    "_CLIENT_BATTLE_PAGE", 
    "_CLIENT_PRB_ACTION_NAME", 
    "_client_DynamicObjectCacheClass", 
    "_client_arenaDescrClass", 
    "_client_bannerEntryPointValidatorMethod", 
    "_client_battleControllersRepository", 
    "_client_battleRequiredLibraries", 
    "_client_battleResultStatsCtrlClass", 
    "_client_controlModes", 
    "_client_displayedClassTagGetter", 
    "_client_dynamicViewsForMonitoring", 
    "_client_gameControllers", 
    "_client_hangarEventBannerType", 
    "_client_lobbyRequiredLibraries", 
    "_client_messengerServerFormatters", 
    "_client_modeSelectorItemsClass", 
    "_client_prbEntityClass", 
    "_client_prbEntryPointClass", 
    "_client_selectorColumn", 
    "_client_selectorItemsCreator", 
    "_client_sharedControllersRepository"
  ], 
  "bases": [
    "story_mode_common.battle_mode.StoryModeBattleMode"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### story_mode_personality.ClientStoryModeBattleMode._client_DynamicObjectCacheClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### story_mode_personality.ClientStoryModeBattleMode._client_arenaDescrClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### story_mode_personality.ClientStoryModeBattleMode._client_bannerEntryPointValidatorMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### story_mode_personality.ClientStoryModeBattleMode._client_battleControllersRepository

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### story_mode_personality.ClientStoryModeBattleMode._client_battleRequiredLibraries

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### story_mode_personality.ClientStoryModeBattleMode._client_battleResultStatsCtrlClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### story_mode_personality.ClientStoryModeBattleMode._client_controlModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### story_mode_personality.ClientStoryModeBattleMode._client_displayedClassTagGetter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### story_mode_personality.ClientStoryModeBattleMode._client_dynamicViewsForMonitoring

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### story_mode_personality.ClientStoryModeBattleMode._client_gameControllers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### story_mode_personality.ClientStoryModeBattleMode._client_hangarEventBannerType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### story_mode_personality.ClientStoryModeBattleMode._client_lobbyRequiredLibraries

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### story_mode_personality.ClientStoryModeBattleMode._client_messengerServerFormatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

**Additional Topics:** Client-Server Communication, Battle Logic, Equipment and Consumables, Social Features and Communication

### story_mode_personality.ClientStoryModeBattleMode._client_modeSelectorItemsClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### story_mode_personality.ClientStoryModeBattleMode._client_prbEntityClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

**Additional Topics:** Battle Logic, BigWorld Engine, Client-Server Communication, Entities and Components

### story_mode_personality.ClientStoryModeBattleMode._client_prbEntryPointClass

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### story_mode_personality.ClientStoryModeBattleMode._client_selectorColumn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### story_mode_personality.ClientStoryModeBattleMode._client_selectorItemsCreator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### story_mode_personality.ClientStoryModeBattleMode._client_sharedControllersRepository

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.ClientStoryModeBattleMode"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### story_mode_personality.HAS_DEV_RESOURCES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### story_mode_personality.HintScope

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "LOCAL_STORY", 
    "NEWBIE", 
    "STORY_MODE", 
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

**Additional Topics:** Equipment and Consumables

### story_mode_personality.HintScope._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.HintScope"
}

**Additional Topics:** Equipment and Consumables

### story_mode_personality.IStoryModeFadingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "hide", 
    "show"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### story_mode_personality.IStoryModeFadingController.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.IStoryModeFadingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### story_mode_personality.IStoryModeFadingController.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.IStoryModeFadingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### story_mode_personality.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### story_mode_personality.OnboardingArcadeControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_isLockTargetDisabled", 
    "_storyModeCtrl", 
    "handleKeyEvent", 
    "isWinMessageShown", 
    "onChangeControlModeByScroll"
  ], 
  "bases": [
    "story_mode.avatar_input_handler.control_modes.LockTargetDisabler", 
    "story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlModeStartCamera"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### story_mode_personality.OnboardingArcadeControlMode._isLockTargetDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.OnboardingArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### story_mode_personality.OnboardingArcadeControlMode.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.OnboardingArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode_personality.OnboardingArcadeControlMode.isWinMessageShown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.OnboardingArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### story_mode_personality.OnboardingArcadeControlMode.onChangeControlModeByScroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.OnboardingArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### story_mode_personality.OnboardingRepository

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "create"
  ], 
  "bases": [
    "story_mode.gui.battle_control.controllers.repository.StoryModeRepository"
  ]
}

**Additional Topics:** Equipment and Consumables

### story_mode_personality.OnboardingRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.OnboardingRepository"
}

**Additional Topics:** Equipment and Consumables

### story_mode_personality.OnboardingSniperControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_isLockTargetDisabled", 
    "_storyModeCtrl"
  ], 
  "bases": [
    "story_mode.avatar_input_handler.control_modes.LockTargetDisabler", 
    "AvatarInputHandler.control_modes.SniperControlMode"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### story_mode_personality.OnboardingSniperControlMode._isLockTargetDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.OnboardingSniperControlMode"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### story_mode_personality.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### story_mode_personality.SMEntityViewMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_MOVE_CMDS", 
    "_aimOffset", 
    "_guiSessionProvider", 
    "_showMessage", 
    "camera", 
    "create", 
    "curVehicleID", 
    "destroy", 
    "disable", 
    "enable", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isEnabled", 
    "isSelfVehicle"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.IControlMode"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode_personality.SMEntityViewMode._showMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgName, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.SMEntityViewMode"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode_personality.SMEntityViewMode.camera

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.SMEntityViewMode"
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### story_mode_personality.SMEntityViewMode.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.SMEntityViewMode"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode_personality.SMEntityViewMode.curVehicleID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.SMEntityViewMode"
}

**Additional Topics:** Vehicles, BigWorld Engine, Entities and Components, Equipment and Consumables

### story_mode_personality.SMEntityViewMode.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.SMEntityViewMode"
}

**Additional Topics:** BigWorld Engine, Damage and Destruction, Entities and Components, Equipment and Consumables

### story_mode_personality.SMEntityViewMode.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.SMEntityViewMode"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode_personality.SMEntityViewMode.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.SMEntityViewMode"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode_personality.SMEntityViewMode.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.SMEntityViewMode"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode_personality.SMEntityViewMode.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.SMEntityViewMode"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Events and Handlers

### story_mode_personality.SMEntityViewMode.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.SMEntityViewMode"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode_personality.SMEntityViewMode.isSelfVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.SMEntityViewMode"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### story_mode_personality.SMStrategicMapCaseControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "MODE_NAME", 
    "_createCamera", 
    "enable"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode.MapCaseControlMode"
  ]
}

**Additional Topics:** Equipment and Consumables

### story_mode_personality.SMStrategicMapCaseControlMode._createCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.SMStrategicMapCaseControlMode"
}

**Additional Topics:** Camera and View, Equipment and Consumables

### story_mode_personality.SMStrategicMapCaseControlMode.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.SMStrategicMapCaseControlMode"
}

**Additional Topics:** Equipment and Consumables

### story_mode_personality.StoryModeArcadeControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_isLockTargetDisabled"
  ], 
  "bases": [
    "story_mode.avatar_input_handler.control_modes.LockTargetDisabler", 
    "story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlModeStartCamera"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### story_mode_personality.StoryModeArcadeControlMode._isLockTargetDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.StoryModeArcadeControlMode"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### story_mode_personality.StoryModeArcadeMinefieldControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "AvatarInputHandler.MapCaseMode.AracdeMinefieldControleMode"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### story_mode_personality.StoryModeEventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "NAME", 
    "_controller", 
    "_onSettingsUpdated", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "inProgressDescription", 
    "introDescription", 
    "isMode", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "showTimerBeforeEventEnd", 
    "timerValue"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### story_mode_personality.StoryModeEventBanner._onSettingsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.StoryModeEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### story_mode_personality.StoryModeEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.StoryModeEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### story_mode_personality.StoryModeEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.StoryModeEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### story_mode_personality.StoryModeEventBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.StoryModeEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### story_mode_personality.StoryModeEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.StoryModeEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### story_mode_personality.StoryModeEventBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.StoryModeEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### story_mode_personality.StoryModeEventBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.StoryModeEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### story_mode_personality.StoryModeEventBanner.onAppear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.StoryModeEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### story_mode_personality.StoryModeEventBanner.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.StoryModeEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### story_mode_personality.StoryModeEventBanner.onDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.StoryModeEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### story_mode_personality.StoryModeEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.StoryModeEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### story_mode_personality.StoryModeEventBanner.showTimerBeforeEventEnd

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.StoryModeEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### story_mode_personality.StoryModeEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.StoryModeEventBanner"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### story_mode_personality.StoryModeFadingController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getFadeManager", 
    "_hideImmediately", 
    "hide", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "show"
  ], 
  "bases": [
    "story_mode.skeletons.story_mode_fading_controller.IStoryModeFadingController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### story_mode_personality.StoryModeFadingController._getFadeManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, layerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.StoryModeFadingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### story_mode_personality.StoryModeFadingController._hideImmediately

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.StoryModeFadingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### story_mode_personality.StoryModeFadingController.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.StoryModeFadingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### story_mode_personality.StoryModeFadingController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.StoryModeFadingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### story_mode_personality.StoryModeFadingController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.StoryModeFadingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### story_mode_personality.StoryModeFadingController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.StoryModeFadingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### story_mode_personality.StoryModeFadingController.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.StoryModeFadingController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### story_mode_personality.StoryModeNewbieBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "NAME", 
    "_controller", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "inProgressDescription", 
    "introDescription", 
    "isMode", 
    "onClick", 
    "playAppearAnim"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

**Additional Topics:** Equipment and Consumables

### story_mode_personality.StoryModeNewbieBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.StoryModeNewbieBanner"
}

**Additional Topics:** Equipment and Consumables

### story_mode_personality.StoryModeNewbieBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.StoryModeNewbieBanner"
}

**Additional Topics:** Equipment and Consumables

### story_mode_personality.StoryModeNewbieBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.StoryModeNewbieBanner"
}

**Additional Topics:** Equipment and Consumables

### story_mode_personality.StoryModeNewbieBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.StoryModeNewbieBanner"
}

**Additional Topics:** Equipment and Consumables

### story_mode_personality.StoryModeNewbieBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.StoryModeNewbieBanner"
}

**Additional Topics:** Equipment and Consumables

### story_mode_personality.StoryModeNewbieBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.StoryModeNewbieBanner"
}

**Additional Topics:** Equipment and Consumables

### story_mode_personality.StoryModeNewbieBanner.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.StoryModeNewbieBanner"
}

**Additional Topics:** Equipment and Consumables

### story_mode_personality.StoryModeNewbieBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_personality.StoryModeNewbieBanner"
}

**Additional Topics:** Equipment and Consumables

### story_mode_personality.StoryModeRepository

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories._ControllersRepository"
  ]
}

**Additional Topics:** Equipment and Consumables

### story_mode_personality.StoryModeRepository.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.StoryModeRepository"
}

**Additional Topics:** Equipment and Consumables

### story_mode_personality.StoryModeSharedRepository

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getMessagesController"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.SharedControllersRepository"
  ]
}

**Additional Topics:** Equipment and Consumables

### story_mode_personality.StoryModeSharedRepository.getMessagesController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.StoryModeSharedRepository"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### story_mode_personality.StoryModeSniperControlMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_isLockTargetDisabled"
  ], 
  "bases": [
    "story_mode.avatar_input_handler.control_modes.LockTargetDisabler", 
    "AvatarInputHandler.control_modes.SniperControlMode"
  ]
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### story_mode_personality.StoryModeSniperControlMode._isLockTargetDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode_personality.StoryModeSniperControlMode"
}

**Additional Topics:** Aiming and Accuracy, Equipment and Consumables

### story_mode_personality.fini

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### story_mode_personality.getDisplayedClassTag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleType, defaultClassTag)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### story_mode_personality.getSchemaManager

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### story_mode_personality.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### story_mode_personality.initGuiTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiConstants, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### story_mode_personality.initScaleformGuiTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiConstants, personality)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### story_mode_personality.preInit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### story_mode_personality.registerScaleformBattlePackages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (guiType, packages)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, File System and Packages, User Interface

### story_mode_personality.registerScaleformLobbyPackages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (packages)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### story_mode_personality.start

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- story_mode_personality.ClientStoryModeBattleMode - **INHERITS** -> story_mode_common.battle_mode.StoryModeBattleMode (Runtime class __bases__)
- story_mode_personality.ClientStoryModeBattleMode - **DECLARES_PROPERTY** -> story_mode_personality.ClientStoryModeBattleMode._client_arenaDescrClass (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode - **DECLARES_PROPERTY** -> story_mode_personality.ClientStoryModeBattleMode._client_modeSelectorItemsClass (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode - **DECLARES_PROPERTY** -> story_mode_personality.ClientStoryModeBattleMode._client_sharedControllersRepository (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode - **DECLARES_PROPERTY** -> story_mode_personality.ClientStoryModeBattleMode._client_controlModes (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode - **DECLARES_PROPERTY** -> story_mode_personality.ClientStoryModeBattleMode._client_gameControllers (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode - **DECLARES_PROPERTY** -> story_mode_personality.ClientStoryModeBattleMode._client_lobbyRequiredLibraries (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode - **DECLARES_PROPERTY** -> story_mode_personality.ClientStoryModeBattleMode._client_battleResultStatsCtrlClass (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode - **DECLARES_PROPERTY** -> story_mode_personality.ClientStoryModeBattleMode._client_bannerEntryPointValidatorMethod (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode - **DECLARES_PROPERTY** -> story_mode_personality.ClientStoryModeBattleMode._client_battleControllersRepository (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode - **DECLARES_PROPERTY** -> story_mode_personality.ClientStoryModeBattleMode._client_dynamicViewsForMonitoring (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode - **DECLARES_PROPERTY** -> story_mode_personality.ClientStoryModeBattleMode._client_prbEntryPointClass (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode - **DECLARES_PROPERTY** -> story_mode_personality.ClientStoryModeBattleMode._client_selectorItemsCreator (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode - **DECLARES_PROPERTY** -> story_mode_personality.ClientStoryModeBattleMode._client_selectorColumn (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode - **DECLARES_PROPERTY** -> story_mode_personality.ClientStoryModeBattleMode._client_messengerServerFormatters (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode - **DECLARES_PROPERTY** -> story_mode_personality.ClientStoryModeBattleMode._client_hangarEventBannerType (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode - **DECLARES_PROPERTY** -> story_mode_personality.ClientStoryModeBattleMode._client_displayedClassTagGetter (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode - **DECLARES_PROPERTY** -> story_mode_personality.ClientStoryModeBattleMode._client_battleRequiredLibraries (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode - **DECLARES_PROPERTY** -> story_mode_personality.ClientStoryModeBattleMode._client_DynamicObjectCacheClass (Runtime property descriptor)
- story_mode_personality.ClientStoryModeBattleMode - **DECLARES_PROPERTY** -> story_mode_personality.ClientStoryModeBattleMode._client_prbEntityClass (Runtime property descriptor)
- story_mode_personality.StoryModeArcadeControlMode - **INHERITS** -> story_mode.avatar_input_handler.control_modes.LockTargetDisabler (Runtime class __bases__)
- story_mode_personality.StoryModeArcadeControlMode - **INHERITS** -> story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlModeStartCamera (Runtime class __bases__)
- story_mode_personality.StoryModeArcadeControlMode - **DECLARES_METHOD** -> story_mode_personality.StoryModeArcadeControlMode._isLockTargetDisabled (Runtime class dictionary)
- story_mode_personality.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode_personality - **IMPORTS** -> story_mode.account_settings (Runtime module namespace reference)
- story_mode_personality - **IMPORTS** -> story_mode_common.battle_mode (Runtime module namespace reference)
- story_mode_personality - **IMPORTS** -> story_mode_common.story_mode_constants (Runtime module namespace reference)
- story_mode_personality.OnboardingSniperControlMode - **INHERITS** -> story_mode.avatar_input_handler.control_modes.LockTargetDisabler (Runtime class __bases__)
- story_mode_personality.OnboardingSniperControlMode - **INHERITS** -> AvatarInputHandler.control_modes.SniperControlMode (Runtime class __bases__)
- story_mode_personality.OnboardingSniperControlMode - **DECLARES_METHOD** -> story_mode_personality.OnboardingSniperControlMode._isLockTargetDisabled (Runtime class dictionary)
- story_mode_personality.SMStrategicMapCaseControlMode - **INHERITS** -> AvatarInputHandler.MapCaseMode.MapCaseControlMode (Runtime class __bases__)
- story_mode_personality.SMStrategicMapCaseControlMode - **DECLARES_METHOD** -> story_mode_personality.SMStrategicMapCaseControlMode.enable (Runtime class dictionary)
- story_mode_personality.SMStrategicMapCaseControlMode - **DECLARES_METHOD** -> story_mode_personality.SMStrategicMapCaseControlMode._createCamera (Runtime class dictionary)
- story_mode_personality - **IMPORTS** -> story_mode.configs.sm_client_settings (Runtime module namespace reference)
- story_mode_personality.StoryModeSharedRepository - **INHERITS** -> gui.battle_control.controllers.repositories.SharedControllersRepository (Runtime class __bases__)
- story_mode_personality.StoryModeSharedRepository - **DECLARES_METHOD** -> story_mode_personality.StoryModeSharedRepository.getMessagesController (Runtime class dictionary)
- story_mode_personality.SMEntityViewMode - **INHERITS** -> AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- story_mode_personality.SMEntityViewMode - **DECLARES_METHOD** -> story_mode_personality.SMEntityViewMode.enable (Runtime class dictionary)
- story_mode_personality.SMEntityViewMode - **DECLARES_METHOD** -> story_mode_personality.SMEntityViewMode.handleMouseEvent (Runtime class dictionary)
- story_mode_personality.SMEntityViewMode - **DECLARES_METHOD** -> story_mode_personality.SMEntityViewMode.disable (Runtime class dictionary)
- story_mode_personality.SMEntityViewMode - **DECLARES_METHOD** -> story_mode_personality.SMEntityViewMode.handleKeyEvent (Runtime class dictionary)
- story_mode_personality.SMEntityViewMode - **DECLARES_METHOD** -> story_mode_personality.SMEntityViewMode.isSelfVehicle (Runtime class dictionary)
- story_mode_personality.SMEntityViewMode - **DECLARES_METHOD** -> story_mode_personality.SMEntityViewMode.create (Runtime class dictionary)
- story_mode_personality.SMEntityViewMode - **DECLARES_METHOD** -> story_mode_personality.SMEntityViewMode.isEnabled (Runtime class dictionary)
- story_mode_personality.SMEntityViewMode - **DECLARES_METHOD** -> story_mode_personality.SMEntityViewMode._showMessage (Runtime class dictionary)
- story_mode_personality.SMEntityViewMode - **DECLARES_PROPERTY** -> story_mode_personality.SMEntityViewMode.camera (Runtime property descriptor)
- story_mode_personality.SMEntityViewMode - **DECLARES_METHOD** -> story_mode_personality.SMEntityViewMode.destroy (Runtime class dictionary)
- story_mode_personality.SMEntityViewMode - **DECLARES_PROPERTY** -> story_mode_personality.SMEntityViewMode.curVehicleID (Runtime property descriptor)
- story_mode_personality.StoryModeRepository - **INHERITS** -> gui.battle_control.controllers.repositories._ControllersRepository (Runtime class __bases__)
- story_mode_personality.StoryModeRepository - **DECLARES_METHOD** -> story_mode_personality.StoryModeRepository.create (Runtime class dictionary)
- story_mode_personality.ClientEventBattleMode - **INHERITS** -> story_mode_personality.ClientStoryModeBattleMode (Runtime class __bases__)
- story_mode_personality.ClientEventBattleMode - **DECLARES_PROPERTY** -> story_mode_personality.ClientEventBattleMode._client_hangarEventBannerType (Runtime property descriptor)
- story_mode_personality.ClientEventBattleMode - **DECLARES_PROPERTY** -> story_mode_personality.ClientEventBattleMode._client_bannerEntryPointValidatorMethod (Runtime property descriptor)
- story_mode_personality.CTRL_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode_personality - **IMPORTS** -> story_mode.gui.app_loader.observers (Runtime module namespace reference)
- story_mode_personality - **IMPORTS** -> story_mode.gui.battle_control.battle_constant (Runtime module namespace reference)
- story_mode_personality - **IMPORTS** -> story_mode.gui.story_mode_gui_constants (Runtime module namespace reference)
- story_mode_personality.StoryModeArcadeMinefieldControlMode - **INHERITS** -> AvatarInputHandler.MapCaseMode.AracdeMinefieldControleMode (Runtime class __bases__)
- story_mode_personality.OnboardingRepository - **INHERITS** -> story_mode.gui.battle_control.controllers.repository.StoryModeRepository (Runtime class __bases__)
- story_mode_personality.OnboardingRepository - **DECLARES_METHOD** -> story_mode_personality.OnboardingRepository.create (Runtime class dictionary)
- story_mode_personality.StoryModeFadingController - **INHERITS** -> story_mode.skeletons.story_mode_fading_controller.IStoryModeFadingController (Runtime class __bases__)
- story_mode_personality.StoryModeFadingController - **DECLARES_METHOD** -> story_mode_personality.StoryModeFadingController.hide (Runtime class dictionary)
- story_mode_personality.StoryModeFadingController - **DECLARES_METHOD** -> story_mode_personality.StoryModeFadingController.show (Runtime class dictionary)
- story_mode_personality.StoryModeFadingController - **DECLARES_METHOD** -> story_mode_personality.StoryModeFadingController._getFadeManager (Runtime class dictionary)
- story_mode_personality.StoryModeFadingController - **DECLARES_METHOD** -> story_mode_personality.StoryModeFadingController.onDisconnected (Runtime class dictionary)
- story_mode_personality.StoryModeFadingController - **DECLARES_METHOD** -> story_mode_personality.StoryModeFadingController.onAccountBecomePlayer (Runtime class dictionary)
- story_mode_personality.StoryModeFadingController - **DECLARES_METHOD** -> story_mode_personality.StoryModeFadingController.onAvatarBecomePlayer (Runtime class dictionary)
- story_mode_personality.StoryModeFadingController - **DECLARES_METHOD** -> story_mode_personality.StoryModeFadingController._hideImmediately (Runtime class dictionary)
- story_mode_personality - **IMPORTS** -> story_mode.gui.battle_control.controllers.equipment_ctrl (Runtime module namespace reference)
- story_mode_personality - **IMPORTS** -> gui.battle_hints.battle_hints_overlap_controller (Runtime module namespace reference)
- story_mode_personality.OnboardingArcadeControlMode - **INHERITS** -> story_mode.avatar_input_handler.control_modes.LockTargetDisabler (Runtime class __bases__)
- story_mode_personality.OnboardingArcadeControlMode - **INHERITS** -> story_mode.avatar_input_handler.control_modes.StoryModeArcadeControlModeStartCamera (Runtime class __bases__)
- story_mode_personality.OnboardingArcadeControlMode - **DECLARES_METHOD** -> story_mode_personality.OnboardingArcadeControlMode.handleKeyEvent (Runtime class dictionary)
- story_mode_personality.OnboardingArcadeControlMode - **DECLARES_METHOD** -> story_mode_personality.OnboardingArcadeControlMode.onChangeControlModeByScroll (Runtime class dictionary)
- story_mode_personality.OnboardingArcadeControlMode - **DECLARES_METHOD** -> story_mode_personality.OnboardingArcadeControlMode._isLockTargetDisabled (Runtime class dictionary)
- story_mode_personality.OnboardingArcadeControlMode - **DECLARES_PROPERTY** -> story_mode_personality.OnboardingArcadeControlMode.isWinMessageShown (Runtime property descriptor)
- story_mode_personality.IStoryModeFadingController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode_personality.IStoryModeFadingController - **DECLARES_METHOD** -> story_mode_personality.IStoryModeFadingController.hide (Runtime class dictionary)
- story_mode_personality.IStoryModeFadingController - **DECLARES_METHOD** -> story_mode_personality.IStoryModeFadingController.show (Runtime class dictionary)
- story_mode_personality.ClientOnboardingBattleMode - **INHERITS** -> story_mode_personality.ClientStoryModeBattleMode (Runtime class __bases__)
- story_mode_personality.ClientOnboardingBattleMode - **DECLARES_PROPERTY** -> story_mode_personality.ClientOnboardingBattleMode._client_controlModes (Runtime property descriptor)
- story_mode_personality.ClientOnboardingBattleMode - **DECLARES_PROPERTY** -> story_mode_personality.ClientOnboardingBattleMode._client_lobbyRequiredLibraries (Runtime property descriptor)
- story_mode_personality.ClientOnboardingBattleMode - **DECLARES_PROPERTY** -> story_mode_personality.ClientOnboardingBattleMode._client_battleControllersRepository (Runtime property descriptor)
- story_mode_personality.StoryModeEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- story_mode_personality.StoryModeEventBanner - **DECLARES_PROPERTY** -> story_mode_personality.StoryModeEventBanner.introDescription (Runtime property descriptor)
- story_mode_personality.StoryModeEventBanner - **DECLARES_PROPERTY** -> story_mode_personality.StoryModeEventBanner.showTimerBeforeEventEnd (Runtime property descriptor)
- story_mode_personality.StoryModeEventBanner - **DECLARES_METHOD** -> story_mode_personality.StoryModeEventBanner._onSettingsUpdated (Runtime class dictionary)
- story_mode_personality.StoryModeEventBanner - **DECLARES_METHOD** -> story_mode_personality.StoryModeEventBanner.onClick (Runtime class dictionary)
- story_mode_personality.StoryModeEventBanner - **DECLARES_METHOD** -> story_mode_personality.StoryModeEventBanner.onAppear (Runtime class dictionary)
- story_mode_personality.StoryModeEventBanner - **DECLARES_PROPERTY** -> story_mode_personality.StoryModeEventBanner.playAppearAnim (Runtime property descriptor)
- story_mode_personality.StoryModeEventBanner - **DECLARES_PROPERTY** -> story_mode_personality.StoryModeEventBanner.isMode (Runtime property descriptor)
- story_mode_personality.StoryModeEventBanner - **DECLARES_PROPERTY** -> story_mode_personality.StoryModeEventBanner.borderColor (Runtime property descriptor)
- story_mode_personality.StoryModeEventBanner - **DECLARES_PROPERTY** -> story_mode_personality.StoryModeEventBanner.bannerState (Runtime property descriptor)
- story_mode_personality.StoryModeEventBanner - **DECLARES_PROPERTY** -> story_mode_personality.StoryModeEventBanner.inProgressDescription (Runtime property descriptor)
- story_mode_personality.StoryModeEventBanner - **DECLARES_METHOD** -> story_mode_personality.StoryModeEventBanner.createToolTipContent (Runtime class dictionary)
- story_mode_personality.StoryModeEventBanner - **DECLARES_PROPERTY** -> story_mode_personality.StoryModeEventBanner.timerValue (Runtime property descriptor)
- story_mode_personality.StoryModeEventBanner - **DECLARES_METHOD** -> story_mode_personality.StoryModeEventBanner.onDisappear (Runtime class dictionary)
- story_mode_personality - **IMPORTS** -> story_mode.gui.battle_control.controllers.equipments_items (Runtime module namespace reference)
- story_mode_personality.HintScope - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode_personality.HintScope - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode_personality.HintScope - **DECLARES_METHOD** -> story_mode_personality.HintScope._member_type_ (Runtime class dictionary)
- story_mode_personality.StoryModeSniperControlMode - **INHERITS** -> story_mode.avatar_input_handler.control_modes.LockTargetDisabler (Runtime class __bases__)
- story_mode_personality.StoryModeSniperControlMode - **INHERITS** -> AvatarInputHandler.control_modes.SniperControlMode (Runtime class __bases__)
- story_mode_personality.StoryModeSniperControlMode - **DECLARES_METHOD** -> story_mode_personality.StoryModeSniperControlMode._isLockTargetDisabled (Runtime class dictionary)
- story_mode_personality.StoryModeNewbieBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- story_mode_personality.StoryModeNewbieBanner - **DECLARES_PROPERTY** -> story_mode_personality.StoryModeNewbieBanner.borderColor (Runtime property descriptor)
- story_mode_personality.StoryModeNewbieBanner - **DECLARES_PROPERTY** -> story_mode_personality.StoryModeNewbieBanner.introDescription (Runtime property descriptor)
- story_mode_personality.StoryModeNewbieBanner - **DECLARES_PROPERTY** -> story_mode_personality.StoryModeNewbieBanner.bannerState (Runtime property descriptor)
- story_mode_personality.StoryModeNewbieBanner - **DECLARES_PROPERTY** -> story_mode_personality.StoryModeNewbieBanner.inProgressDescription (Runtime property descriptor)
- story_mode_personality.StoryModeNewbieBanner - **DECLARES_METHOD** -> story_mode_personality.StoryModeNewbieBanner.createToolTipContent (Runtime class dictionary)
- story_mode_personality.StoryModeNewbieBanner - **DECLARES_METHOD** -> story_mode_personality.StoryModeNewbieBanner.onClick (Runtime class dictionary)
- story_mode_personality.StoryModeNewbieBanner - **DECLARES_PROPERTY** -> story_mode_personality.StoryModeNewbieBanner.playAppearAnim (Runtime property descriptor)
- story_mode_personality.StoryModeNewbieBanner - **DECLARES_PROPERTY** -> story_mode_personality.StoryModeNewbieBanner.isMode (Runtime property descriptor)