# gui.Scaleform.daapi.view.battle.shared.ribbons_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.ribbons_panel
- **Objects:** 146
- **Updated:** 2026-12-02 11:00:52

## Objects

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "ARENA_LISTENER_SCOPE", 
    "BATTLE_EVENTS", 
    "BattleRibbonsPanel", 
    "DAMAGE_SOURCE", 
    "EVENT_BUS_SCOPE", 
    "GRAPHICS", 
    "GameEvent", 
    "IArenaVehiclesController", 
    "IBattleSessionProvider", 
    "ISettingsCore", 
    "R", 
    "RibbonsPanelMeta", 
    "VEHICLE_VIEW_STATE_ID_TO_WEATHER_ZONE_NAME", 
    "_ADDITIONAL_USER_SETTINGS", 
    "_BATTLE_EVENTS_SETTINGS_TO_BATTLE_EFFICIENCY_TYPES", 
    "_BET", 
    "_BRL", 
    "_CHANGE_RIBBON_SOUND_NAME", 
    "_DISPLAY_PRECONDITIONS", 
    "_HIDE_RIBBON_SOUND_NAME", 
    "_RIBBONS_FMTS", 
    "_RIBBON_SOUNDS_ENABLED", 
    "_SHOW_RIBBON_EXP_SOUND_NAME", 
    "_SHOW_RIBBON_SOUND_NAME", 
    "_SOUNDS", 
    "_baseRibbonFormatter", 
    "_criticalHitRibbonFormatter", 
    "_enemiesStunRibbonFormatter", 
    "_enemyDetectionRibbonFormatter", 
    "_epicEventRibbonFormatter", 
    "_formatCounter", 
    "_getVehicleData", 
    "_healthAddedFormatter", 
    "_killRibbonFormatter", 
    "_logger", 
    "_perkRibbonFormatter", 
    "_receivedCriticalHitRibbonFormatter", 
    "_receivedRamRibbonFormatter", 
    "_singleVehRibbonFormatter", 
    "_weatherZoneRibbonFormatter", 
    "absolute_import", 
    "avatar_getter", 
    "backport", 
    "dependency", 
    "g_eventBus", 
    "isBattleRoyale", 
    "isLowPreset", 
    "isSpawnedBot", 
    "logging", 
    "ribbons_aggregator", 
    "tankmen", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ARENA_LISTENER_SCOPE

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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BATTLE_EVENTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BASE_CAPTURE", 
    "BASE_CAPTURE_DROP", 
    "BLOCKED_DAMAGE", 
    "CREW_PERKS", 
    "ENEMIES_STUN", 
    "ENEMY_ASSIST_STUN", 
    "ENEMY_BURNING", 
    "ENEMY_CRITICAL_HIT", 
    "ENEMY_DETECTION", 
    "ENEMY_DETECTION_DAMAGE", 
    "ENEMY_HP_DAMAGE", 
    "ENEMY_KILL", 
    "ENEMY_RAM_ATTACK", 
    "ENEMY_TRACK_DAMAGE", 
    "ENEMY_WORLD_COLLISION", 
    "EVENT_NAME", 
    "RECEIVED_CRITS", 
    "RECEIVED_DAMAGE", 
    "SHOW_IN_BATTLE", 
    "VEHICLE_INFO"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_BattleRibbonsPanel__addRibbon", 
    "_BattleRibbonsPanel__checkControllingOwnVehicle", 
    "_BattleRibbonsPanel__checkUserPreferences", 
    "_BattleRibbonsPanel__invalidateRibbon", 
    "_BattleRibbonsPanel__onGUIVisibilityChanged", 
    "_BattleRibbonsPanel__onRibbonAdded", 
    "_BattleRibbonsPanel__onRibbonUpdated", 
    "_BattleRibbonsPanel__playSound", 
    "_BattleRibbonsPanel__setUserPrefference", 
    "_BattleRibbonsPanel__setupView", 
    "_BattleRibbonsPanel__updateRibbon", 
    "_canBeShown", 
    "_dispose", 
    "_getRibbonFormatter", 
    "_getRibbonsConfig", 
    "_onSettingsChanged", 
    "_populate", 
    "_processDelayedRibbons", 
    "_shouldShowRibbon", 
    "addVehicleInfo", 
    "getBattleEventsSettingsToBattleEfficiencyTypes", 
    "getCtrlScope", 
    "isVisible", 
    "onChange", 
    "onHide", 
    "onShow", 
    "sessionProvider", 
    "settingsCore", 
    "updateVehiclesInfo", 
    "userPreferences"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.RibbonsPanelMeta.RibbonsPanelMeta", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__addRibbon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__checkControllingOwnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__checkUserPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__invalidateRibbon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onGUIVisibilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onRibbonAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onRibbonUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__playSound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__setUserPrefference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingName, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__setupView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__updateRibbon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._canBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._getRibbonFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._getRibbonsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._processDelayedRibbons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._shouldShowRibbon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.getBattleEventsSettingsToBattleEfficiencyTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.isVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.onChange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.onHide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbonId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.onShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbonId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.userPreferences

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.DAMAGE_SOURCE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ARTILLERY", 
    "BOMBERS", 
    "HIDE", 
    "PLAYER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GRAPHICS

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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GRAPHICS.getColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GRAPHICS"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GRAPHICS.getCustomColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GRAPHICS"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GRAPHICS.getScreenConstants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GRAPHICS"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GameEvent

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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "addVehicleInfo", 
    "getCtrlScope", 
    "invalidateArenaInfo", 
    "invalidateFogOfWarEnabledFlag", 
    "invalidateFogOfWarHiddenVehiclesFlag", 
    "invalidatePlayerStatus", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesInfo", 
    "invalidateVehiclesStats", 
    "updatePriorityChatCommand", 
    "updateTriggeredChatCommands", 
    "updateVehiclesInfo", 
    "updateVehiclesStats"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.battle_control.arena_info.interfaces.IContactsController"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.invalidatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.invalidateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.updatePriorityChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, chatCommand, durationMS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.updateTriggeredChatCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatCommands, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.updateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore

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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.R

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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "as_addBattleEfficiencyEventS", 
    "as_resetS", 
    "as_setSettingsS", 
    "as_setupS", 
    "as_updateBattleEfficiencyEventS", 
    "onChange", 
    "onHide", 
    "onShow"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.as_addBattleEfficiencyEventS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbonType, ribbonId, leftFieldStr, vehName, vehType, rightFieldStr, bonusLabelIndex, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.as_resetS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.as_setSettingsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible, isExtendedAnim, isWithRibbonName, isWithVehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.as_setupS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, items, isExtendedAnim, isVisible, isWithRibbonName, isWithVehName, bonusLabels)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.as_updateBattleEfficiencyEventS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbonType, ribbonId, leftFieldStr, vehName, vehType, rightFieldStr, bonusLabelIndex, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.onChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbonId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.onHide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbonId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.onShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ribbonId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._BET

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 81, 
  "attribute_names": [
    "ARMOR", 
    "ASSIST", 
    "ASSIST_BY_ABILITY", 
    "ASSIST_SPOT", 
    "ASSIST_STUN", 
    "ASSIST_TRACK", 
    "BASE_CAPTURE_BLOCKED", 
    "BERSERKER", 
    "BURN", 
    "CAPTURE", 
    "COMMANDER_COORDINATION", 
    "COMMANDER_EAGLE_EYE", 
    "COMMANDER_EMERGENCY", 
    "COMMANDER_HOLD_LINE", 
    "COMMANDER_STAY_SHARP", 
    "COMMANDER_TUTOR", 
    "CRITS", 
    "DAMAGE", 
    "DAMAGE_BY_AIRSTRIKE", 
    "DAMAGE_BY_ARTILLERY", 
    "DAMAGE_BY_BATTLESHIP", 
    "DAMAGE_BY_DESTROYER", 
    "DAMAGE_BY_MINEFIELD", 
    "DEALT_DMG_BY_CLING_BRANDER", 
    "DEALT_DMG_BY_CORRODING_SHOT", 
    "DEALT_DMG_BY_FIRE_CIRCLE", 
    "DEALT_DMG_BY_THUNDER_STRIKE", 
    "DEATH_ZONE", 
    "DEFENCE", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "DESTRUCTION", 
    "DETECTION", 
    "DRIVER_BULLETPROOF", 
    "DRIVER_MOTOR_EXPERT", 
    "DRIVER_SUSPENSION_REPAIR", 
    "ENEMY_SECTOR_CAPTURED", 
    "FIRE_DAMAGE_ZONE", 
    "GUNNER_FOCUS", 
    "GUNNER_LONE_WOLF", 
    "HE_ROCKET", 
    "LOADER_DESPERADO", 
    "LOADER_INTUITION", 
    "LOADER_MELEE", 
    "LOADER_SECOND_CHANCE", 
    "MINEFIELD_ZONE", 
    "PERK", 
    "RADIOMAN_EXPERT", 
    "RADIOMAN_SIDE_BY_SIDE", 
    "RADIOMAN_THREAT_SEARCH", 
    "RAM", 
    "RECEIVED_BURN", 
    "RECEIVED_BY_AIRSTRIKE", 
    "RECEIVED_BY_ARTILLERY", 
    "RECEIVED_BY_CLING_BRANDER", 
    "RECEIVED_BY_CORRODING_SHOT", 
    "RECEIVED_BY_DEATH_ZONE", 
    "RECEIVED_BY_FIRE_CIRCLE", 
    "RECEIVED_BY_MINEFIELD", 
    "RECEIVED_BY_SMOKE", 
    "RECEIVED_BY_THUNDER_STRIKE", 
    "RECEIVED_CRITS", 
    "RECEIVED_DAMAGE", 
    "RECEIVED_DMG_BY_SPAWNED_BOT", 
    "RECEIVED_HE_ROCKET", 
    "RECEIVED_RAM", 
    "RECEIVED_WORLD_COLLISION", 
    "SPAWNED_BOT_DMG", 
    "STATIC_DEATH_ZONE", 
    "STUN", 
    "TEAM_DESTRUCTION", 
    "VEHICLE_HEALTH_ADDED", 
    "VEHICLE_RECOVERY", 
    "WEATHER_ZONE", 
    "WORLD_COLLISION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._BRL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "BASE_BONUS_LABEL", 
    "NO_BONUS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._CHANGE_RIBBON_SOUND_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

increment_ribbon_counter

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._HIDE_RIBBON_SOUND_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

hide_ribbon

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._RIBBON_SOUNDS_ENABLED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._SHOW_RIBBON_EXP_SOUND_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

show_ribbon_role_exp

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._SHOW_RIBBON_SOUND_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

show_ribbon

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._baseRibbonFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ribbon, arenaDP, updater)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._criticalHitRibbonFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ribbon, arenaDP, updater)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._enemiesStunRibbonFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ribbon, arenaDP, updater)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._enemyDetectionRibbonFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ribbon, arenaDP, updater)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._epicEventRibbonFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ribbon, arenaDP, updater)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._formatCounter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (counter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._getVehicleData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaDP, vehArenaID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._healthAddedFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ribbon, arenaDP, updater)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._killRibbonFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ribbon, arenaDP, updater)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._logger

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

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._perkRibbonFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ribbon, arenaDP, updater)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._receivedCriticalHitRibbonFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ribbon, arenaDP, updater)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._receivedRamRibbonFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ribbon, arenaDP, updater)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._singleVehRibbonFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ribbon, arenaDP, updater)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel._weatherZoneRibbonFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ribbon, arenaDP, updater)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.isBattleRoyale

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleTags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.isLowPreset

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_panel.isSpawnedBot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleTags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BATTLE_EVENTS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.as_resetS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.onShow (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.as_updateBattleEfficiencyEventS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.onHide (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.as_setupS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.as_setSettingsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.onChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.RibbonsPanelMeta.as_addBattleEfficiencyEventS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel - **INHERITS** -> gui.Scaleform.daapi.view.meta.RibbonsPanelMeta.RibbonsPanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.onShow (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__setUserPrefference (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._canBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__checkControllingOwnVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onRibbonAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._shouldShowRibbon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__updateRibbon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.getBattleEventsSettingsToBattleEfficiencyTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onGUIVisibilityChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.onChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.onHide (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._getRibbonFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._getRibbonsConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__invalidateRibbon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__addRibbon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__playSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._processDelayedRibbons (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__checkUserPreferences (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.updateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.isVisible (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.userPreferences (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__onRibbonUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel.getCtrlScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.BattleRibbonsPanel._BattleRibbonsPanel__setupView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GameEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GRAPHICS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GRAPHICS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GRAPHICS.getColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GRAPHICS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GRAPHICS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.ribbons_panel.GRAPHICS.getScreenConstants (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel._BET - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.DAMAGE_SOURCE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel._BRL - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.ribbons_panel.ARENA_LISTENER_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)