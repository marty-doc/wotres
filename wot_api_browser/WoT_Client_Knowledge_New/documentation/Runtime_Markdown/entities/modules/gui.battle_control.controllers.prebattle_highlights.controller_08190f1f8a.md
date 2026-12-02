# gui.battle_control.controllers.prebattle_highlights.controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.prebattle_highlights.controller
- **Objects:** 246
- **Updated:** 2026-12-02 11:04:09

## Objects

### gui.battle_control.controllers.prebattle_highlights.controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/prebattle_highlights/controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 56, 
  "attribute_names": [
    "ARENA_LISTENER_SCOPE", 
    "ARENA_PERIOD", 
    "BATTLE_CTRL_ID", 
    "BattleReplay", 
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "EMPTY_SEQUENCE_LAYER_VALUE", 
    "EVENT_BUS_SCOPE", 
    "Enum", 
    "Event", 
    "GAME", 
    "GRAPHICS", 
    "GameEvent", 
    "IArenaPeriodController", 
    "IBattleSessionProvider", 
    "IGameplayLogic", 
    "ILobbyContext", 
    "ISettingsCore", 
    "InputHandler", 
    "Keys", 
    "PBHPrefabLoader", 
    "PBHViewingLogInfo", 
    "PbhGameLogicObserver", 
    "PbhSequenceHandler", 
    "PbhSounds", 
    "PbhSubSystemsNames", 
    "PbhVehicleAppearanceMover", 
    "PbhWindowHandler", 
    "PrebattleHighlightsController", 
    "PrebattleHighlightsEventLogger", 
    "PrebattleHighlightsLogKeys", 
    "PrefabLoaderStatus", 
    "SoundGroups", 
    "TANK_SIZE_LOWER_BOUNDS", 
    "TankSizes", 
    "ViewComponentsController", 
    "_logger", 
    "absolute_import", 
    "constants", 
    "dependency", 
    "g_eventBus", 
    "getInputHandler", 
    "getVehicleAABB", 
    "logging", 
    "selectItemByTankSize", 
    "timeUntilEndOfPeriod", 
    "typing", 
    "viewvalues", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.ARENA_LISTENER_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CONTACTS", 
    "INVITATIONS", 
    "LOAD", 
    "OVERRIDE_SETTINGS", 
    "PERIOD", 
    "POSITIONS", 
    "TEAMS_BASES", 
    "VEHICLES", 
    "VIEW_POINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.ARENA_PERIOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 80, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.CTRL_MODE_NAME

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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.Enum"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.Enum"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.GAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 76, 
  "attribute_names": [
    "ANONYMIZER", 
    "BATTLE_LOADING_INFO", 
    "BATTLE_LOADING_RANKED_INFO", 
    "CAROUSEL_TYPE", 
    "CHAT_CONTACTS_LIST_ONLY", 
    "COMMANDER_CAM", 
    "COMP7_MINIMAP_SIZE", 
    "CUSTOMIZATION_DISPLAY_TYPE", 
    "DATE_TIME_MESSAGE_INDEX", 
    "DISABLE_BATTLE_CHAT", 
    "DISPLAY_PLATOON_MEMBERS", 
    "DOUBLE_CAROUSEL_TYPE", 
    "DYNAMIC_CAMERA", 
    "ENABLE_BATTLE_NOTIFIER", 
    "ENABLE_OL_FILTER", 
    "ENABLE_REPAIR_TIMER", 
    "ENABLE_SERVER_AIM", 
    "ENABLE_SPAM_FILTER", 
    "ENABLE_SPEEDOMETER", 
    "EPIC_RANDOM_PLAYERS_PANELS_STATE", 
    "GAMEPLAY_CTF", 
    "GAMEPLAY_MASK", 
    "HANGAR_CAM_PARALLAX_ENABLED", 
    "HANGAR_CAM_PERIOD", 
    "HULLLOCK_ENABLED", 
    "INCREASED_ZOOM", 
    "INVITES_FROM_FRIENDS", 
    "LENS_EFFECT", 
    "LIMITED_UI_ACTIVE", 
    "LOGIN_SERVER_SELECTION", 
    "MINIMAP_ALPHA", 
    "MINIMAP_ALPHA_ENABLED", 
    "MINIMAP_DRAW_RANGE", 
    "MINIMAP_MAX_VIEW_RANGE", 
    "MINIMAP_MIN_SPOTTING_RANGE", 
    "MINIMAP_SIZE", 
    "MINIMAP_VIEW_RANGE", 
    "NEWBIE_BATTLE_HINTS", 
    "NEWBIE_PREBATTLE_HINTS", 
    "PLAYERS_PANELS_SHOW_LEVELS", 
    "PLAYERS_PANELS_SHOW_TYPES", 
    "PLAYERS_PANELS_STATE", 
    "POSTMORTEM_MODE", 
    "PRE_COMMANDER_CAM", 
    "RECEIVE_CLAN_INVITES_NOTIFICATIONS", 
    "RECEIVE_FRIENDSHIP_REQUEST", 
    "RECEIVE_INVITES_IN_BATTLE", 
    "REPLAY_ENABLED", 
    "SCROLL_SMOOTHING", 
    "SHOW_ARTY_HIT_ON_MAP", 
    "SHOW_DAMAGE_ICON", 
    "SHOW_DATE_MESSAGE", 
    "SHOW_DOGTAG_TO_KILLER", 
    "SHOW_KILLERS_DOGTAG", 
    "SHOW_MARKS_ON_GUN", 
    "SHOW_PERSONAL_ANIMATED_DOGTAG", 
    "SHOW_SECTOR_ON_MAP", 
    "SHOW_TIME_MESSAGE", 
    "SHOW_VECTOR_ON_MAP", 
    "SHOW_VEHICLES_COUNTER", 
    "SHOW_VEHICLE_HP_IN_MINIMAP", 
    "SHOW_VEHICLE_HP_IN_PLAYERS_PANEL", 
    "SHOW_VEH_MODELS_ON_MAP", 
    "SHOW_VICTIMS_DOGTAG", 
    "SNIPER_MODE_BY_SHIFT", 
    "SNIPER_MODE_STABILIZATION", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_ZOOM", 
    "STORE_RECEIVER_IN_BATTLE", 
    "SWITCH_SETUPS_IN_LOADING", 
    "TRAINING_MINIMAP_SIZE", 
    "UNIT_FILTER", 
    "VEHICLE_CAROUSEL_STATS", 
    "W2GT_ENABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.GRAPHICS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 70, 
  "attribute_names": [
    "BORDERLESS_SIZE", 
    "BRIGHTNESS_CORRECTION", 
    "COLOR_BLIND", 
    "COLOR_FILTER_IMAGES", 
    "COLOR_FILTER_INTENSITY", 
    "COLOR_FILTER_SETTING", 
    "COLOR_GRADING_TECHNIQUE", 
    "CONTRAST_CORRECTION", 
    "CUSTOM_AA_MODE", 
    "DECOR_LEVEL", 
    "DRR_AUTOSCALER_ENABLED", 
    "DYNAMIC_FOV_ENABLED", 
    "DYNAMIC_RENDERER", 
    "EFFECTS_QUALITY", 
    "FAR_PLANE", 
    "FLORA_QUALITY", 
    "FOV", 
    "GAMMA_SETTING", 
    "GRAPHICS_QUALITY_HD_SD", 
    "GRAPHICS_QUALITY_HD_SD_HIGH", 
    "GRAPHICS_SETTINGS_LIST", 
    "HAVOK_ENABLED", 
    "HAVOK_QUALITY", 
    "IGB_HARDWARE_ACCELERATION", 
    "INCREASE_EFFECTS_CONTRAST_ENABLED", 
    "INTERFACE_SCALE", 
    "IS_SD_QUALITY", 
    "LIGHTING_QUALITY", 
    "MONITOR", 
    "MOTION_BLUR_QUALITY", 
    "MSAA_QUALITY", 
    "NATIVE_RESOLUTION", 
    "OBJECT_LOD", 
    "POST_PROCESSING_QUALITY", 
    "PRESETS", 
    "QUALITY_PRESET", 
    "REFRESH_RATE", 
    "RENDER_PIPELINE", 
    "RENDER_PIPELINE_QUALITY", 
    "RESOLUTION", 
    "SATURATION_CORRECTON", 
    "SEMITRANSPARENT_LEAVES_ENABLED", 
    "SHADER_DEBUG", 
    "SHADOWS_QUALITY", 
    "SHOW_PREBATTLE_HIGHLIGHTS", 
    "SNIPER_MODE_EFFECTS_QUALITY", 
    "SNIPER_MODE_GRASS_ENABLED", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_MODE_TERRAIN_TESSELLATION_ENABLED", 
    "SPEEDTREE_QUALITY", 
    "TERRAIN_QUALITY", 
    "TERRAIN_TESSELLATION_ENABLED", 
    "TESSELLATION_SUPPORTED", 
    "TEXTURE_QUALITY", 
    "TRACK_PHYSICS_QUALITY", 
    "TRIPLE_BUFFERED", 
    "VEHICLE_DUST_ENABLED", 
    "VEHICLE_TRACES_ENABLED", 
    "VERTICAL_SYNC", 
    "VIDEO_MODE", 
    "VISIBILITY_TUNNEL", 
    "WATER_QUALITY", 
    "WINDOW_MODE", 
    "WINDOW_SIZE", 
    "getColorSettings", 
    "getCustomColorSettings", 
    "getScreenConstants", 
    "presets"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Graphics and Rendering

### gui.battle_control.controllers.prebattle_highlights.controller.GRAPHICS.getColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.GRAPHICS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Graphics and Rendering

### gui.battle_control.controllers.prebattle_highlights.controller.GRAPHICS.getCustomColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.GRAPHICS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Graphics and Rendering

### gui.battle_control.controllers.prebattle_highlights.controller.GRAPHICS.getScreenConstants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.GRAPHICS"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Graphics and Rendering

### gui.battle_control.controllers.prebattle_highlights.controller.GameEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ARENA_BORDER_TYPE_CHANGED", 
    "BATTLE_LOADING", 
    "CALLOUT_DISPLAY_EVENT", 
    "CHANGE_AMMUNITION_SETUP", 
    "CHANGE_APP_RESOLUTION", 
    "CHARGE_RELEASED", 
    "CHOICE_CONSUMABLE", 
    "COMMANDER_HINT", 
    "CONTROL_MODE_CHANGE", 
    "CROSSHAIR_VIEW", 
    "CROSSHAIR_VISIBILITY", 
    "DESTROY_TIMERS_PANEL", 
    "EVENT_STATS", 
    "FADE_OUT_AND_IN", 
    "FULL_STATS", 
    "FULL_STATS_PERSONAL_RESERVES", 
    "FULL_STATS_QUEST_PROGRESS", 
    "GO_TO_PREBATTLE_HIGHLIGHTS", 
    "GUI_VISIBILITY", 
    "GUN_MARKER_VISIBILITY", 
    "HIDE_BTN_HINT", 
    "HIDE_CURSOR", 
    "HIDE_EXTERNAL_COMPONENTS", 
    "HIDE_LOBBY_SUB_CONTAINER_ITEMS", 
    "HIDE_VEHICLE_UPGRADE", 
    "MARKERS_2D_VISIBILITY", 
    "MINIMAP_CMD", 
    "MINIMAP_VISIBLE_CMD", 
    "NEXT_PLAYERS_PANEL_MODE", 
    "ON_BACKGROUND_ALPHA_CHANGE", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "PLAYING_TIME_ON_ARENA", 
    "POINT_OF_INTEREST_ADDED", 
    "POINT_OF_INTEREST_REMOVED", 
    "PREBATTLE_INPUT_STATE_LOCKED", 
    "PRE_CHARGE", 
    "RADIAL_MENU_CMD", 
    "RESPOND_TO_CALLOUT", 
    "RETURN_FROM_PREBATTLE_HIGHLIGHTS", 
    "REVEAL_LOBBY_SUB_CONTAINER_ITEMS", 
    "ROLE_HINT_TOGGLE", 
    "SCREEN_SHOT_MADE", 
    "SHOW_BTN_HINT", 
    "SHOW_CURSOR", 
    "SHOW_EXTENDED_INFO", 
    "SHOW_EXTERNAL_COMPONENTS", 
    "SNIPER_CAMERA_TRANSITION", 
    "TOGGLE_DEBUG_PIERCING_PANEL", 
    "TOGGLE_GUI", 
    "TOGGLE_VOIP_CHANNEL_ENABLED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IArenaPeriodController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getCtrlScope", 
    "invalidatePeriodInfo", 
    "setPeriodInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IArenaPeriodController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IArenaPeriodController.invalidatePeriodInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, endTime, length, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.prebattle_highlights.controller.IArenaPeriodController.setPeriodInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, endTime, length, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IArenaPeriodController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic.addOneshotObserver

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic.addStateEnterBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic.addStateExitBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic.addStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic.goToLoginByDisconnectRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic.goToLoginByError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic.goToLoginByEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic.goToLoginByKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic.goToLoginByRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic.postStateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic.quitFromGame

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic.removeStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_PBHPrefabLoader__getPetBattlePrefabByID", 
    "_PBHPrefabLoader__loadPets", 
    "_PBHPrefabLoader__onPrefabLoaded", 
    "_PBHPrefabLoader__petController", 
    "_PBHPrefabLoader__sessionProvider", 
    "_PBHPrefabLoader__togglePBHSpacePrefab", 
    "clear", 
    "loadPBHPrefab", 
    "reset", 
    "status"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader._PBHPrefabLoader__getPetBattlePrefabByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader._PBHPrefabLoader__loadPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader._PBHPrefabLoader__onPrefabLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objects, queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader._PBHPrefabLoader__togglePBHSpacePrefab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, activate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader.loadPBHPrefab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PBHViewingLogInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PBHViewingLogInfo(sequence_layer, historical_level, was_historical_compliance)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "historical_level", 
    "sequence_layer", 
    "was_historical_compliance"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.controller.PBHViewingLogInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PBHViewingLogInfo"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.controller.PBHViewingLogInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PBHViewingLogInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PBHViewingLogInfo"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.controller.PBHViewingLogInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PBHViewingLogInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PBHViewingLogInfo"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.controller.PBHViewingLogInfo.historical_level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PBHViewingLogInfo"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.controller.PBHViewingLogInfo.sequence_layer

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PBHViewingLogInfo"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.controller.PBHViewingLogInfo.was_historical_compliance

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PBHViewingLogInfo"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_PbhGameLogicObserver__gameplayLogic", 
    "_PbhGameLogicObserver__onArenaPeriodChange", 
    "_PbhGameLogicObserver__tryCallReadyCallback", 
    "clear", 
    "isObservingState", 
    "isReady", 
    "onEnterState", 
    "postPbhEnd", 
    "startFlow", 
    "stopFlow", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "gui.battle_control.controllers.prebattle_highlights.sub_systems.base_sub_system.BasePbhSubSystem", 
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver._PbhGameLogicObserver__onArenaPeriodChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver._PbhGameLogicObserver__tryCallReadyCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver.postPbhEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver.startFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver.stopFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver"
}

**Additional Topics:** Events and Handlers, Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver"
}

**Additional Topics:** Events and Handlers, Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_PbhSequenceHandler__handleAnimationEvent", 
    "_PbhSequenceHandler__handlePbhEndsEvent", 
    "_PbhSequenceHandler__handlePbhPetHighlightAnim", 
    "_PbhSequenceHandler__handleStartPbhStageEvent", 
    "_PbhSequenceHandler__lobbyContext", 
    "_PbhSequenceHandler__notifyAnimationEnded", 
    "_PbhSequenceHandler__sessionProvider", 
    "clear", 
    "getSequenceData", 
    "getSequenceLayerInfo", 
    "isReady", 
    "prepareSequences", 
    "startFlow", 
    "stopFlow", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "gui.battle_control.controllers.prebattle_highlights.sub_systems.base_sub_system.BasePbhSubSystem"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler._PbhSequenceHandler__handleAnimationEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler"
}

**Additional Topics:** Events and Handlers, Animation, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler._PbhSequenceHandler__handlePbhEndsEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler._PbhSequenceHandler__handlePbhPetHighlightAnim

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler._PbhSequenceHandler__handleStartPbhStageEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler._PbhSequenceHandler__notifyAnimationEnded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler"
}

**Additional Topics:** Events and Handlers, Animation, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler.getSequenceData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler.getSequenceLayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler.prepareSequences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, layer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler.startFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler.stopFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler"
}

**Additional Topics:** Events and Handlers, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PbhSounds

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ENTER_EVENT", 
    "ESC_EVENT", 
    "EXIT_EVENT", 
    "GROUP", 
    "GROUP_OFF", 
    "GROUP_ON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PbhSubSystemsNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "GAME_LOGIC_OBSERVER", 
    "SEQUENCE_HANDLER", 
    "VEHICLE_APPEARANCE_MOVER", 
    "WINDOW_HANDLER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.controller.PbhSubSystemsNames._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhSubSystemsNames"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Platform and System Integration

### gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_PbhVehicleAppearanceMover__getVehicleEntities", 
    "_PbhVehicleAppearanceMover__moveVehicles", 
    "_PbhVehicleAppearanceMover__resetVehiclePositions", 
    "_PbhVehicleAppearanceMover__sessionProvider", 
    "_vehiclesWaiter", 
    "clear", 
    "getPresentingVehiclesData", 
    "historicalOutfitCompliance", 
    "isReady", 
    "startFlow", 
    "stopFlow", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "gui.battle_control.controllers.prebattle_highlights.sub_systems.base_sub_system.BasePbhSubSystem"
  ]
}

**Additional Topics:** Vehicles, Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover._PbhVehicleAppearanceMover__getVehicleEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover"
}

**Additional Topics:** Vehicles, Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover._PbhVehicleAppearanceMover__moveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover"
}

**Additional Topics:** Vehicles, Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover._PbhVehicleAppearanceMover__resetVehiclePositions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover"
}

**Additional Topics:** Vehicles, Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover._vehiclesWaiter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover"
}

**Additional Topics:** Vehicles, Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover"
}

**Additional Topics:** Vehicles, Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover.getPresentingVehiclesData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover"
}

**Additional Topics:** Vehicles, Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover.historicalOutfitCompliance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover"
}

**Additional Topics:** Vehicles, Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover"
}

**Additional Topics:** Vehicles, Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover.startFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover"
}

**Additional Topics:** Vehicles, Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover.stopFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover"
}

**Additional Topics:** Vehicles, Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover"
}

**Additional Topics:** Vehicles, Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover"
}

**Additional Topics:** Vehicles, Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_PbhWindowHandler__handleBattleLoading", 
    "_PbhWindowHandler__onPBHWindowReady", 
    "_PbhWindowHandler__onWindowAccessibilityChanged", 
    "_PbhWindowHandler__preload", 
    "clear", 
    "forceStopFlow", 
    "inFade", 
    "isReady", 
    "preload", 
    "startFlow", 
    "stopFlow", 
    "subscribe", 
    "toggleFadeManager", 
    "unsubscribe"
  ], 
  "bases": [
    "gui.battle_control.controllers.prebattle_highlights.sub_systems.base_sub_system.BasePbhSubSystem"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler._PbhWindowHandler__handleBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler._PbhWindowHandler__onPBHWindowReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler._PbhWindowHandler__onWindowAccessibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isAccessible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler._PbhWindowHandler__preload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler.forceStopFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler.inFade

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler.preload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler.startFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler.stopFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler.toggleFadeManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler"
}

**Additional Topics:** Events and Handlers, User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_PrebattleHighlightsController__end", 
    "_PrebattleHighlightsController__finishHighlights", 
    "_PrebattleHighlightsController__gameplayLogic", 
    "_PrebattleHighlightsController__isTooLateToStart", 
    "_PrebattleHighlightsController__lobbyCtx", 
    "_PrebattleHighlightsController__sessionProvider", 
    "_PrebattleHighlightsController__settingsCore", 
    "_PrebattleHighlightsController__skipPrebattleHighlights", 
    "_PrebattleHighlightsController__start", 
    "displayingHighlights", 
    "gameLogicObserver", 
    "getControllerID", 
    "getCtrlScope", 
    "getPBHSize", 
    "handleEscClose", 
    "invalidatePeriodInfo", 
    "meetsHistoricalCompliance", 
    "pbhWasShown", 
    "sequenceHandler", 
    "setWinnersStats", 
    "startControl", 
    "stopControl", 
    "vehicleAppearanceMover", 
    "vehiclesData", 
    "windowHandler", 
    "winnersStats"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaPeriodController", 
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController._PrebattleHighlightsController__end

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController._PrebattleHighlightsController__finishHighlights

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController._PrebattleHighlightsController__isTooLateToStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, sequenceLayerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController._PrebattleHighlightsController__skipPrebattleHighlights

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController._PrebattleHighlightsController__start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.displayingHighlights

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.gameLogicObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.getPBHSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.handleEscClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.invalidatePeriodInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, endTime, length, additionalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.meetsHistoricalCompliance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.pbhWasShown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.sequenceHandler

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.setWinnersStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, winners)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleCtx, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.vehicleAppearanceMover

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController"
}

**Additional Topics:** Vehicles, Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.vehiclesData

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.windowHandler

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.winnersStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsEventLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "logSkipViewingEvent", 
    "logStartViewingAction", 
    "logStopViewingAction", 
    "logUnfocusClientEvent", 
    "reset"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsEventLogger.logSkipViewingEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsEventLogger"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsEventLogger.logStartViewingAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsEventLogger"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsEventLogger.logStopViewingAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsEventLogger"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsEventLogger.logUnfocusClientEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsEventLogger"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsEventLogger.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsEventLogger"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsLogKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ESC", 
    "FULLY_VIEWED", 
    "NOT_ENOUGH_TIME", 
    "PBH", 
    "PBH_OUT_OF_FOCUS", 
    "SETTINGS_HISTORICAL", 
    "SETTINGS_PBH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsLogKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsLogKeys"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PrefabLoaderStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "FAILED", 
    "INITIAL", 
    "LOADED", 
    "LOADING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.PrefabLoaderStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.PrefabLoaderStatus"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.TankSizes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BIG", 
    "MEDIUM", 
    "ORDERED_SIZES", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_highlights.controller.ViewComponentsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_viewComponents", 
    "clearViewComponents", 
    "setViewComponents"
  ], 
  "bases": [
    "gui.battle_control.view_components.IViewComponentsController"
  ]
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.ViewComponentsController.clearViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ViewComponentsController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.ViewComponentsController.setViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.controller.ViewComponentsController"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.prebattle_highlights.controller._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.prebattle_highlights.controller.getInputHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (avatar=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.getVehicleAABB

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collisions)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_highlights.controller.selectItemByTankSize

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.prebattle_highlights.controller.timeUntilEndOfPeriod

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.controller.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.prebattle_highlights.controller.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

## Relationships

- gui.battle_control.controllers.prebattle_highlights.controller.PbhSounds - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.controller.TankSizes - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.controller.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.controller.GAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.controller.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.controller - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver - **INHERITS** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.base_sub_system.BasePbhSubSystem (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver.startFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver._PbhGameLogicObserver__tryCallReadyCallback (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver.onEnterState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver.subscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver.isReady (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver.unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver.stopFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver.postPbhEnd (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver._PbhGameLogicObserver__onArenaPeriodChange (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhGameLogicObserver.isObservingState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler - **INHERITS** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.base_sub_system.BasePbhSubSystem (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler.isReady (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler._PbhSequenceHandler__handleStartPbhStageEvent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler.subscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler._PbhSequenceHandler__handlePbhPetHighlightAnim (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler.unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler.stopFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler._PbhSequenceHandler__handlePbhEndsEvent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler.prepareSequences (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler._PbhSequenceHandler__handleAnimationEvent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler.startFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler.getSequenceLayerInfo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler.getSequenceData (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhSequenceHandler._PbhSequenceHandler__notifyAnimationEnded (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller - **IMPORTS** -> Keys (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover - **INHERITS** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.base_sub_system.BasePbhSubSystem (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover._PbhVehicleAppearanceMover__resetVehiclePositions (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover.startFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover.getPresentingVehiclesData (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover.isReady (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover.subscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover.unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover.historicalOutfitCompliance (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover.stopFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover._PbhVehicleAppearanceMover__moveVehicles (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover._PbhVehicleAppearanceMover__getVehicleEntities (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhVehicleAppearanceMover._vehiclesWaiter (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.prebattle_highlights.controller.PBHViewingLogInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.controller.PBHViewingLogInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PBHViewingLogInfo._make (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PBHViewingLogInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PBHViewingLogInfo._replace (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PBHViewingLogInfo - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.controller.PBHViewingLogInfo.historical_level (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.controller.PBHViewingLogInfo - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PBHViewingLogInfo._asdict (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PBHViewingLogInfo - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.controller.PBHViewingLogInfo.sequence_layer (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.controller.PBHViewingLogInfo - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.controller.PBHViewingLogInfo.was_historical_compliance (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsEventLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsEventLogger - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsEventLogger.reset (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsEventLogger - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsEventLogger.logStartViewingAction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsEventLogger - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsEventLogger.logSkipViewingEvent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsEventLogger - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsEventLogger.logStopViewingAction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsEventLogger - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsEventLogger.logUnfocusClientEvent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader.status (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader.reset (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader._PBHPrefabLoader__getPetBattlePrefabByID (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader._PBHPrefabLoader__togglePBHSpacePrefab (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader._PBHPrefabLoader__onPrefabLoaded (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader.loadPBHPrefab (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PBHPrefabLoader._PBHPrefabLoader__loadPets (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PrefabLoaderStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.controller.PrefabLoaderStatus - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PrefabLoaderStatus._member_type_ (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.GameEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.controller - **IMPORTS** -> gui.InputHandler (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.controller - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaPeriodController (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController - **INHERITS** -> gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.winnersStats (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.windowHandler (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.handleEscClose (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.displayingHighlights (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController._PrebattleHighlightsController__start (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.getPBHSize (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController._PrebattleHighlightsController__skipPrebattleHighlights (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.pbhWasShown (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.setWinnersStats (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.gameLogicObserver (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.meetsHistoricalCompliance (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.invalidatePeriodInfo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController._PrebattleHighlightsController__finishHighlights (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.sequenceHandler (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.vehicleAppearanceMover (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController.vehiclesData (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController._PrebattleHighlightsController__isTooLateToStart (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsController._PrebattleHighlightsController__end (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IArenaPeriodController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.controller.IArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IArenaPeriodController.getCtrlScope (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IArenaPeriodController.invalidatePeriodInfo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IArenaPeriodController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IArenaPeriodController.setPeriodInfo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.update (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.GRAPHICS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.controller.GRAPHICS - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.GRAPHICS.getColorSettings (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.GRAPHICS - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.GRAPHICS - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.GRAPHICS.getScreenConstants (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.isReady (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.applySetting (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.fini (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.packSettings (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.init (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.getSetting (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.storages (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.options (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.applySettings (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic.stop (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic.tick (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic.start (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.IGameplayLogic.addStateObserver (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsLogKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsLogKeys - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PrebattleHighlightsLogKeys._member_type_ (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.controller.ViewComponentsController - **INHERITS** -> gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.controller.ViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ViewComponentsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ViewComponentsController - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.ViewComponentsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.ARENA_LISTENER_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler - **INHERITS** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.base_sub_system.BasePbhSubSystem (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler.preload (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler._PbhWindowHandler__onPBHWindowReady (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler.isReady (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler - **DECLARES_PROPERTY** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler.inFade (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler.forceStopFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler.subscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler.unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler.stopFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler._PbhWindowHandler__onWindowAccessibilityChanged (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler._PbhWindowHandler__preload (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler._PbhWindowHandler__handleBattleLoading (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler.startFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhWindowHandler.toggleFadeManager (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.controller.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.controller.Enum - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.Enum._member_type_ (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.Enum - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.Enum._convert (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhSubSystemsNames - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.controller.PbhSubSystemsNames - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.controller.PbhSubSystemsNames._member_type_ (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.controller.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.controller - **IMPORTS** -> Event (Runtime module namespace reference)