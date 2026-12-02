# gui.battle_control.controllers.drr_scale_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.drr_scale_ctrl
- **Objects:** 40
- **Updated:** 2026-12-02 11:04:03

## Objects

### gui.battle_control.controllers.drr_scale_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/drr_scale_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "DRRScaleController", 
    "Event", 
    "GRAPHICS", 
    "IBattleController", 
    "ISettingsCore", 
    "Keys", 
    "absolute_import", 
    "dependency", 
    "drr_scale", 
    "g_repeatKeyHandlers", 
    "weakref"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.drr_scale_ctrl.BATTLE_CTRL_ID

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.drr_scale_ctrl.DRRScaleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_DRRScaleController__handleRepeatKeyEvent", 
    "getControllerID", 
    "handleKey", 
    "settingsCore", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.drr_scale_ctrl.DRRScaleController._DRRScaleController__handleRepeatKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.DRRScaleController"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.drr_scale_ctrl.DRRScaleController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.DRRScaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.drr_scale_ctrl.DRRScaleController.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, isDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.DRRScaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.drr_scale_ctrl.DRRScaleController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.DRRScaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.drr_scale_ctrl.DRRScaleController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.DRRScaleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.drr_scale_ctrl.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.drr_scale_ctrl.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.Event"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.drr_scale_ctrl.GRAPHICS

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Graphics and Rendering

### gui.battle_control.controllers.drr_scale_ctrl.GRAPHICS.getColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.GRAPHICS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Graphics and Rendering

### gui.battle_control.controllers.drr_scale_ctrl.GRAPHICS.getCustomColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.GRAPHICS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Graphics and Rendering

### gui.battle_control.controllers.drr_scale_ctrl.GRAPHICS.getScreenConstants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.GRAPHICS"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Graphics and Rendering

### gui.battle_control.controllers.drr_scale_ctrl.IBattleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.drr_scale_ctrl.IBattleController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.drr_scale_ctrl.IBattleController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.drr_scale_ctrl.IBattleController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.IBattleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Resources and Configuration

### gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

## Relationships

- gui.battle_control.controllers.drr_scale_ctrl - **IMPORTS** -> helpers.drr_scale (Runtime module namespace reference)
- gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.isReady (Runtime property descriptor)
- gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.applySetting (Runtime class dictionary)
- gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.fini (Runtime class dictionary)
- gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.packSettings (Runtime class dictionary)
- gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.clear (Runtime class dictionary)
- gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.init (Runtime class dictionary)
- gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.getSetting (Runtime class dictionary)
- gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.storages (Runtime property descriptor)
- gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore - **DECLARES_PROPERTY** -> gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.options (Runtime property descriptor)
- gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.applySettings (Runtime class dictionary)
- gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore - **DECLARES_METHOD** -> gui.battle_control.controllers.drr_scale_ctrl.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.battle_control.controllers.drr_scale_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.drr_scale_ctrl - **IMPORTS** -> Keys (Runtime module namespace reference)
- gui.battle_control.controllers.drr_scale_ctrl.DRRScaleController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.drr_scale_ctrl.DRRScaleController - **DECLARES_METHOD** -> gui.battle_control.controllers.drr_scale_ctrl.DRRScaleController._DRRScaleController__handleRepeatKeyEvent (Runtime class dictionary)
- gui.battle_control.controllers.drr_scale_ctrl.DRRScaleController - **DECLARES_METHOD** -> gui.battle_control.controllers.drr_scale_ctrl.DRRScaleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.drr_scale_ctrl.DRRScaleController - **DECLARES_METHOD** -> gui.battle_control.controllers.drr_scale_ctrl.DRRScaleController.handleKey (Runtime class dictionary)
- gui.battle_control.controllers.drr_scale_ctrl.DRRScaleController - **DECLARES_METHOD** -> gui.battle_control.controllers.drr_scale_ctrl.DRRScaleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.drr_scale_ctrl.DRRScaleController - **DECLARES_METHOD** -> gui.battle_control.controllers.drr_scale_ctrl.DRRScaleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.drr_scale_ctrl - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.battle_control.controllers.drr_scale_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.drr_scale_ctrl.IBattleController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.drr_scale_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.drr_scale_ctrl.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.drr_scale_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.drr_scale_ctrl.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.drr_scale_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.drr_scale_ctrl.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.drr_scale_ctrl.GRAPHICS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.drr_scale_ctrl.GRAPHICS - **DECLARES_METHOD** -> gui.battle_control.controllers.drr_scale_ctrl.GRAPHICS.getColorSettings (Runtime class dictionary)
- gui.battle_control.controllers.drr_scale_ctrl.GRAPHICS - **DECLARES_METHOD** -> gui.battle_control.controllers.drr_scale_ctrl.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- gui.battle_control.controllers.drr_scale_ctrl.GRAPHICS - **DECLARES_METHOD** -> gui.battle_control.controllers.drr_scale_ctrl.GRAPHICS.getScreenConstants (Runtime class dictionary)
- gui.battle_control.controllers.drr_scale_ctrl.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.battle_control.controllers.drr_scale_ctrl.Event - **DECLARES_METHOD** -> gui.battle_control.controllers.drr_scale_ctrl.Event.clear (Runtime class dictionary)
- gui.battle_control.controllers.drr_scale_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)