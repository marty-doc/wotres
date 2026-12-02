# gui.Scaleform.daapi.view.battle.shared.indicators

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.indicators
- **Objects:** 298
- **Updated:** 2026-12-02 11:00:47

## Objects

### gui.Scaleform.daapi.view.battle.shared.indicators

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 103, 
  "attribute_names": [
    "BigWorld", 
    "CONST_CONTAINER", 
    "CROSSHAIR_VIEW_ID", 
    "DAMAGEINDICATOR", 
    "DAMAGE_INDICATOR", 
    "DAMAGE_INDICATOR_TYPE", 
    "DEPTH_OF_Aim", 
    "DEVICE_STATES_RANGE", 
    "DEVICE_STATE_CRITICAL", 
    "DEVICE_STATE_DESTROYED", 
    "DEVICE_STATE_NORMAL", 
    "DIRECT_DETECTION_TYPE", 
    "DamageIndicatorMeta", 
    "Flash", 
    "GRAPHICS", 
    "GUI", 
    "GUI_SETTINGS", 
    "HIT_INDICATOR_MAX_ON_SCREEN", 
    "HitType", 
    "IBattleSessionProvider", 
    "IDirectionIndicator", 
    "IHitIndicator", 
    "INGAME_GUI", 
    "ISettingsCore", 
    "ISpottingIndicator", 
    "InputKeyMode", 
    "LOG_DEBUG", 
    "LOG_DEBUG_DEV", 
    "LOG_WARNING", 
    "MS_IN_SECOND", 
    "PREDICTION_INDICATOR_MAX_ON_SCREEN", 
    "PredictionIndicatorMeta", 
    "R", 
    "SCALEFORM", 
    "SIEGE_MODE_CONSTS", 
    "SOUND", 
    "SiegeModeIndicator", 
    "SiegeModeIndicatorMeta", 
    "SightPointerSpottedIndicator", 
    "SightPointerUnderScanningIndicator", 
    "SixthSenseIndicator", 
    "SixthSenseMeta", 
    "SixthSenseSound", 
    "SoftException", 
    "SoundGroups", 
    "TargetDesignatorUnspottedIndicator", 
    "VEHICLE_DEVICE_IN_COMPLEX_ITEM", 
    "VEHICLE_VIEW_STATE", 
    "VehicleMechanicKeys", 
    "_AbstractMarkerVOBuilderFactory", 
    "_ArtyDirectionIndicator", 
    "_CRITICAL_DAMAGE_TYPE_TO_CIRCLE_BG", 
    "_DIRECT_ARTY_INDICATOR_MC_NAME", 
    "_DIRECT_INDICATOR_COMPONENT", 
    "_DIRECT_INDICATOR_MC_NAME", 
    "_DIRECT_INDICATOR_SWF", 
    "_DIRECT_INDICATOR_SWF_SIZE", 
    "_DamageIndicator", 
    "_DirectionIndicator", 
    "_DirectionIndicatorMessage", 
    "_EXTENDED_BLIND_MARKER_TYPE_TO_BG", 
    "_EXTENDED_BLIND_MARKER_TYPE_TO_CIRCLE_BG", 
    "_EXTENDED_MARKER_TYPE_TO_BG", 
    "_EXTENDED_MARKER_TYPE_TO_CIRCLE_BG", 
    "_ExtendedCriticalMarkerVOBuilder", 
    "_ExtendedMarkerVOBuilder", 
    "_ExtendedMarkerVOBuilderFactory", 
    "_MARKER_LARGE_SIZE_THRESHOLD", 
    "_MARKER_SIZE_TYPE", 
    "_MARKER_SMALL_SIZE_THRESHOLD", 
    "_MARKER_TYPE", 
    "_MARKER_TYPE_TO_PRIORITY", 
    "_MarkerData", 
    "_MarkerVOBuilder", 
    "_PredictionIndicator", 
    "_SIEGE_STATE", 
    "_STANDARD_BLIND_MARKER_TYPE_TO_BG", 
    "_STANDARD_MARKER_TYPE_TO_BG", 
    "_StandardMarkerVOBuilder", 
    "_StandardMarkerVOBuilderFactory", 
    "_VIEWS_WITH_INV_CAMERA_ORIENTATION", 
    "absolute_import", 
    "avatar_getter", 
    "backport", 
    "bindSpottingIndicator", 
    "createDamageIndicator", 
    "createDirectIndicator", 
    "createPredictionIndicator", 
    "critsParserGenerator", 
    "dependency", 
    "division", 
    "hasVehicleDescrMechanic", 
    "i18n", 
    "siege_component", 
    "typing", 
    "unbindSpottingIndicator", 
    "xrange"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.CROSSHAIR_VIEW_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ARCADE", 
    "POSTMORTEM", 
    "SNIPER", 
    "STRATEGIC", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.DAMAGEINDICATOR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 62, 
  "attribute_names": [
    "ALLY_AT_SPG", 
    "ALLY_AT_SPG_ELITE", 
    "ALLY_BOSS", 
    "ALLY_HEAVY_TANK", 
    "ALLY_HEAVY_TANK_ELITE", 
    "ALLY_LIGHT_TANK", 
    "ALLY_LIGHT_TANK_ELITE", 
    "ALLY_MEDIUM_TANK", 
    "ALLY_MEDIUM_TANK_ELITE", 
    "ALLY_SPG", 
    "ALLY_SPG_ELITE", 
    "AMMO_CIRCLE", 
    "ARTILLERY", 
    "AT_SPG", 
    "AT_SPG_ELITE", 
    "BLOCKED_BIG", 
    "BLOCKED_MEDIUM", 
    "BLOCKED_SMALL", 
    "BLOCKED_STANDARD", 
    "BLOCK_CIRCLE", 
    "BOMBER", 
    "BOSS", 
    "BUNKER_TURRET", 
    "COMMANDER_CIRCLE", 
    "CRIT", 
    "CRIT_BLIND", 
    "CRIT_CIRCLE", 
    "CRIT_CIRCLE_BLIND", 
    "DAMAGE_BIG", 
    "DAMAGE_BIG_BLIND", 
    "DAMAGE_CIRCLE", 
    "DAMAGE_CIRCLE_BLIND", 
    "DAMAGE_MEDIUM", 
    "DAMAGE_MEDIUM_BLIND", 
    "DAMAGE_SMALL", 
    "DAMAGE_SMALL_BLIND", 
    "DAMAGE_STANDARD", 
    "DAMAGE_STANDARD_BLIND", 
    "DRIVER_CIRCLE", 
    "ENGINE_CIRCLE", 
    "GUNNER_CIRCLE", 
    "GUN_CIRCLE", 
    "HEAVY_TANK", 
    "HEAVY_TANK_ELITE", 
    "LIGHT_TANK", 
    "LIGHT_TANK_ELITE", 
    "MEDIUM_TANK", 
    "MEDIUM_TANK_ELITE", 
    "RADIOMAN_CIRCLE", 
    "RADIO_CIRCLE", 
    "RELOADER_CIRCLE", 
    "SPG", 
    "SPG_ELITE", 
    "TANKS_CIRCLE", 
    "TRACKS_CIRCLE", 
    "TRIPLEX_CIRCLE", 
    "TURRET_CIRCLE", 
    "WHEEL_CIRCLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.DAMAGE_INDICATOR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ANIMATION", 
    "DAMAGE_VALUE", 
    "DYNAMIC_INDICATOR", 
    "PRESET_ALLIES", 
    "PRESET_CRITS", 
    "TYPE", 
    "VEHICLE_INFO"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.DAMAGE_INDICATOR_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "EXTENDED", 
    "STANDARD"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.DEPTH_OF_Aim

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.DEVICE_STATE_CRITICAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

critical

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.indicators.DEVICE_STATE_DESTROYED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

destroyed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.indicators.DEVICE_STATE_NORMAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

normal

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.indicators.DIRECT_DETECTION_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "FORCED", 
    "ILLUMINATION_FLARE", 
    "RAYTRACE", 
    "RECON", 
    "SIGHT_POINTER_DETECTION", 
    "SIGHT_POINTER_IN_SECTOR", 
    "SPECIAL_RECON", 
    "SPECIAL_SIXTH_SENSE_TYPES", 
    "STEALTH_RADAR", 
    "UNSPOTTED"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "as_hideS", 
    "as_setPosition", 
    "as_setScreenSettingsS", 
    "as_setYawS", 
    "as_showExtendedS", 
    "as_showStandardS", 
    "as_updateSettingsS", 
    "destroy"
  ], 
  "bases": [
    "gui.Scaleform.flash_wrapper.Flash"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.as_hideS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.as_setPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posX, posY)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.as_setScreenSettingsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scale, screenWidth, screenHeight)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.as_setYawS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemIdx, yaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.as_showExtendedS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemIdx, bgStr, circleStr, frame, tankName, tankTypeStr, damageValue, isFriendlyFire, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.as_showStandardS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemIdx, bgStr, frame, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.as_updateSettingsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isStandard, isWithTankInfo, isWithAnimation, isWithValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta"
}

**Additional Topics:** Damage and Destruction

### gui.Scaleform.daapi.view.battle.shared.indicators.Flash

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.flash_wrapper.FlashComponentWrapper"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.GRAPHICS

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

### gui.Scaleform.daapi.view.battle.shared.indicators.GRAPHICS.getColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.GRAPHICS"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.GRAPHICS.getCustomColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.GRAPHICS"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.GRAPHICS.getScreenConstants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.GRAPHICS"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.GUI_SETTINGS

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

### gui.Scaleform.daapi.view.battle.shared.indicators.HIT_INDICATOR_MAX_ON_SCREEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.HitType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ARTY_HIT_PREDICTION", 
    "HIT_DAMAGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.HitType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.HitType"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "remove", 
    "setDistance", 
    "setPosition", 
    "setShape", 
    "track"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator.setDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, distance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator.setPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator.setShape

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shape)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator.track

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "destroy", 
    "getBeginAnimationDuration", 
    "getDuration", 
    "getHitType", 
    "hideHitDirection", 
    "invalidateSettings", 
    "setVisible", 
    "showHitDirection"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.getBeginAnimationDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.getDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.getHitType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.hideHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.invalidateSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.showHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, hitData, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1095, 
  "attribute_names": [
    "AIM_ZOOM", 
    "ATTACKREASON_ARTILLERYPROTECTION", 
    "ATTACKREASON_ARTILLERY_SECTOR", 
    "ATTACKREASON_BOMBERS", 
    "BATTLECOMMUNICATION_HINT_DESCRIPTION", 
    "BATTLECOMMUNICATION_HINT_PRESS", 
    "BATTLEENDWARNING_TEXT", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_W2GT_WARNING_GETTINGDATAERROR", 
    "BATTLEMESSENGER_W2GT_WARNING_NODATA", 
    "BATTLEPROGRESS_HINT_DESCRIPTION", 
    "BATTLEPROGRESS_HINT_NOBINDINGKEY", 
    "BATTLEPROGRESS_HINT_PRESS", 
    "BATTLE_NOTIFIER_LOSE", 
    "BATTLE_NOTIFIER_TIE", 
    "BATTLE_NOTIFIER_WIN", 
    "BOT_BOSS", 
    "BOT_ELITE", 
    "BURNOUT_HINT_ENGINEDAMAGED", 
    "BURNOUT_HINT_ENGINEDAMAGEWARNING", 
    "CHAT_EXAMPLE_AFFIRMATIVE", 
    "CHAT_EXAMPLE_ATTACK_ENEMY", 
    "CHAT_EXAMPLE_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_ATK", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_DEF", 
    "CHAT_EXAMPLE_ATTENTION_TO_CELL", 
    "CHAT_EXAMPLE_ATTENTION_TO_POSITION", 
    "CHAT_EXAMPLE_ENUM", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_EAST", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_WEST", 
    "CHAT_EXAMPLE_GOING_THERE", 
    "CHAT_EXAMPLE_HELP_ME", 
    "CHAT_EXAMPLE_HELP_ME_EX", 
    "CHAT_EXAMPLE_NEGATIVE", 
    "CHAT_EXAMPLE_OVERHEATED_GUN", 
    "CHAT_EXAMPLE_POSITIVE", 
    "CHAT_EXAMPLE_RELOADING_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_GUN", 
    "CHAT_EXAMPLE_RELOADING_READY", 
    "CHAT_EXAMPLE_RELOADING_READY_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_UNAVAILABLE", 
    "CHAT_EXAMPLE_SPG_AIM_AREA", 
    "CHAT_EXAMPLE_SUPPORTING_ALLY", 
    "CHAT_EXAMPLE_THANKS", 
    "CHAT_EXAMPLE_TURN_BACK", 
    "CHAT_SHORTCUTS_AFFIRMATIVE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ATTACKING_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_EMPTY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_RELOADING", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_CELL", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION_GRIDINFO", 
    "CHAT_SHORTCUTS_DEFENDING_BASE", 
    "CHAT_SHORTCUTS_DEFENDING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ENUM", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_EAST", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_WEST", 
    "CHAT_SHORTCUTS_GOING_THERE", 
    "CHAT_SHORTCUTS_GOING_THERE_GRIDINFO", 
    "CHAT_SHORTCUTS_HELP_ME", 
    "CHAT_SHORTCUTS_HELP_ME_EX", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_NEGATIVE", 
    "CHAT_SHORTCUTS_OVERHEATED_GUN", 
    "CHAT_SHORTCUTS_POSITIVE", 
    "CHAT_SHORTCUTS_RELOADING_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_GUN", 
    "CHAT_SHORTCUTS_RELOADING_READY", 
    "CHAT_SHORTCUTS_RELOADING_READY_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_UNAVAILABLE", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_EMPTY_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING_GRIDINFO", 
    "CHAT_SHORTCUTS_SUPPORTING_ALLY", 
    "CHAT_SHORTCUTS_THANKS", 
    "CHAT_SHORTCUTS_TURN_BACK", 
    "COLORSETTINGSTIPPANEL_BTNLABEL", 
    "COMMANDERCAM_HINT_DESCRIPTION", 
    "CONSUMABLES_PANEL_EQUIPMENT_COOLDOWNSECONDS", 
    "CONSUMABLES_PANEL_EQUIPMENT_TOOLTIP_EMPTY", 
    "COUNTRIBBONS_MULTISEPARATOR", 
    "CRUISE_CTRL_SPEEDMETRIC", 
    "DAMAGEINDICATOR_FRIENDLYFIRE_NODAMAGELABEL", 
    "DAMAGEINDICATOR_MULTIPLIER", 
    "DAMAGELOG_MULTIPLIER", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_CR", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_HE", 
    "DAMAGELOG_SHELLTYPE_HIGH_EXPLOSIVE", 
    "DAMAGELOG_SHELLTYPE_HOLLOW_CHARGE", 
    "DAMAGE_PANEL_CREW_COMMANDER_DESTROYED", 
    "DAMAGE_PANEL_CREW_COMMANDER_NORMAL", 
    "DAMAGE_PANEL_CREW_DRIVER_DESTROYED", 
    "DAMAGE_PANEL_CREW_DRIVER_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER1_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER2_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER1_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER2_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_NORMAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_NORMAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_NORMAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_ENGINE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_GUN_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_GUN_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_GUN_NORMAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_RADIO_NORMAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TRACK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_NORMAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_WHEEL_NORMAL", 
    "DANGER_ZONE_INDICATOR", 
    "DESTROYTIMER_LIFTOVER", 
    "DEVICES_AMMO_BAY", 
    "DEVICES_CHASSIS", 
    "DEVICES_ENGINE", 
    "DEVICES_FUEL_TANK", 
    "DEVICES_GUN", 
    "DEVICES_LEFT_TRACK", 
    "DEVICES_RADIO", 
    "DEVICES_RIGHT_TRACK", 
    "DEVICES_SURVEING_DEVICE", 
    "DEVICES_TRACK", 
    "DEVICES_TRACK_LEFT", 
    "DEVICES_TRACK_MAIN", 
    "DEVICES_TRACK_OUTER", 
    "DEVICES_TRACK_RIGHT", 
    "DEVICES_TURRET_ROTATOR", 
    "DEVICES_WHEEL", 
    "DEVMAPS_HINT_DESCRIPTION", 
    "DEVMAPS_HINT_PRESS", 
    "DEVMAPS_MAPINFO_INFO", 
    "DEVMAPS_MAPINFO_TEXT", 
    "DISTANCE_METERS", 
    "DYNAMICSQUAD_ALLY_ADD", 
    "DYNAMICSQUAD_ALLY_ANONYMIZED_CLAN", 
    "DYNAMICSQUAD_ALLY_ANONYMIZED_NOCLAN", 
    "DYNAMICSQUAD_ALLY_DISABLED", 
    "DYNAMICSQUAD_ALLY_RECEIVED", 
    "DYNAMICSQUAD_ALLY_WASSENT", 
    "DYNAMICSQUAD_ENEMY_ADD", 
    "DYNAMICSQUAD_ENEMY_DISABLED", 
    "DYNAMICSQUAD_ENEMY_RECEIVED", 
    "DYNAMICSQUAD_ENEMY_WASSENT", 
    "DYNAMICSQUAD_HINT_VOIPTOGGLEKEYLEFT", 
    "DYNAMICSQUAD_HINT_VOIPTOGGLEKEYRIGHT", 
    "DYNAMICSQUAD_INVITE", 
    "EFFICIENCYRIBBONS_AIRSTRIKEDMG", 
    "EFFICIENCYRIBBONS_ARMOR", 
    "EFFICIENCYRIBBONS_ARTILLERYDMG", 
    "EFFICIENCYRIBBONS_ASSISTBYABILITY", 
    "EFFICIENCYRIBBONS_ASSISTSPOT", 
    "EFFICIENCYRIBBONS_ASSISTSTUN", 
    "EFFICIENCYRIBBONS_ASSISTTRACK", 
    "EFFICIENCYRIBBONS_BERSERKER", 
    "EFFICIENCYRIBBONS_BONUSRIBBON", 
    "EFFICIENCYRIBBONS_BURN", 
    "EFFICIENCYRIBBONS_CANNONDMG", 
    "EFFICIENCYRIBBONS_CAPTURE", 
    "EFFICIENCYRIBBONS_CRITS", 
    "EFFICIENCYRIBBONS_DAMAGE", 
    "EFFICIENCYRIBBONS_DAMAGEBYBATTLESHIP", 
    "EFFICIENCYRIBBONS_DAMAGEBYDESTROYER", 
    "EFFICIENCYRIBBONS_DAMAGEBYMINEFIELD", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYCLINGBRANDER", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYCORRODINGSHOT", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYFIRECIRCLE", 
    "EFFICIENCYRIBBONS_DEALTDAMAGEBYTHUNDERSTRIKE", 
    "EFFICIENCYRIBBONS_DEATHZONE", 
    "EFFICIENCYRIBBONS_DEFENCE", 
    "EFFICIENCYRIBBONS_DEFENDERBONUS", 
    "EFFICIENCYRIBBONS_DESTRUCTIBLEDAMAGED", 
    "EFFICIENCYRIBBONS_DESTRUCTIBLEDESTROYED", 
    "EFFICIENCYRIBBONS_DESTRUCTIBLESDEFENDED", 
    "EFFICIENCYRIBBONS_ENEMYSECTORCAPTURED", 
    "EFFICIENCYRIBBONS_ENUM", 
    "EFFICIENCYRIBBONS_FIREDAMAGEZONE", 
    "EFFICIENCYRIBBONS_HEALTHADDED", 
    "EFFICIENCYRIBBONS_HEROCKET", 
    "EFFICIENCYRIBBONS_KILL", 
    "EFFICIENCYRIBBONS_MINEFIELDZONE", 
    "EFFICIENCYRIBBONS_RAM", 
    "EFFICIENCYRIBBONS_RECEIVEDBURN", 
    "EFFICIENCYRIBBONS_RECEIVEDBYCLINGBRANDER", 
    "EFFICIENCYRIBBONS_RECEIVEDBYCORRODINGSHOT", 
    "EFFICIENCYRIBBONS_RECEIVEDBYFIRECIRCLE", 
    "EFFICIENCYRIBBONS_RECEIVEDBYMINEFIELD", 
    "EFFICIENCYRIBBONS_RECEIVEDBYSMOKE", 
    "EFFICIENCYRIBBONS_RECEIVEDBYTHUNDERSTRIKE", 
    "EFFICIENCYRIBBONS_RECEIVEDCRITS", 
    "EFFICIENCYRIBBONS_RECEIVEDDAMAGE", 
    "EFFICIENCYRIBBONS_RECEIVEDDMGBYSPAWNEDBOT", 
    "EFFICIENCYRIBBONS_RECEIVEDHEROCKET", 
    "EFFICIENCYRIBBONS_RECEIVEDRAM", 
    "EFFICIENCYRIBBONS_RECEIVEDWORLDCOLLISION", 
    "EFFICIENCYRIBBONS_SPAWNEDBOTDMG", 
    "EFFICIENCYRIBBONS_SPOTTED", 
    "EFFICIENCYRIBBONS_STATICDEATHZONE", 
    "EFFICIENCYRIBBONS_STUN", 
    "EFFICIENCYRIBBONS_VEHICLERECOVERY", 
    "EFFICIENCYRIBBONS_WORLDCOLLISION", 
    "EFFICIENCYRIBBONS_ZONEBLIZZARD", 
    "EFFICIENCYRIBBONS_ZONEFIRE", 
    "EFFICIENCYRIBBONS_ZONEFOG", 
    "EFFICIENCYRIBBONS_ZONERAIN", 
    "EFFICIENCYRIBBONS_ZONESANDSTORM", 
    "EFFICIENCYRIBBONS_ZONESMOKE", 
    "EFFICIENCYRIBBONS_ZONETORNADO", 
    "EPIC_PLAYERS_PANEL_STATE_HIDDEN_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_HIDDEN_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_HIDDEN_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_PLAYER_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_PLAYER_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_PLAYER_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_TANK_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_TANK_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_MEDIUM_TANK_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_SHORT_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_SHORT_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_SHORT_NOTE", 
    "EPIC_PLAYERS_PANEL_STATE_TOGGLE_BODY", 
    "EPIC_PLAYERS_PANEL_STATE_TOGGLE_HEADER", 
    "EPIC_PLAYERS_PANEL_STATE_TOGGLE_NOTE", 
    "FLAGNOTIFICATION_FLAGABSORBED", 
    "FLAGNOTIFICATION_FLAGCAPTURED", 
    "FLAGNOTIFICATION_FLAGDELIVERED", 
    "FLAGNOTIFICATION_FLAGINBASE", 
    "FLAGS_TIMER", 
    "FORTCONSUMABLES_TIMER_POSTFIX", 
    "GRILLE_STATUS_RELOAD", 
    "GRILLE_STATUS_SPEEDLIMIT", 
    "HELPSCREEN_HINT_DESCRIPTION", 
    "HELPSCREEN_HINT_PRESS", 
    "HELPSCREEN_MAPBOX_DESCRIPTION", 
    "HELPSCREEN_MAPBOX_PRESS", 
    "HELPSCREEN_PILLBOX_DESCRIPTION_ENTER", 
    "HELPSCREEN_PILLBOX_DESCRIPTION_EXITPILLBOX", 
    "HELPSCREEN_PILLBOX_DESCRIPTION_EXITSIEGE", 
    "HELPSCREEN_PILLBOX_NOBINDING", 
    "HELPSCREEN_PILLBOX_PRESS", 
    "HINT_NOBINDINGKEY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.chat_example

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.chat_shortcuts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.efficiencyribbons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.getRewardWindowBtnLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.getRewardWindowDescText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.getRewardWindowHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.getRewardWindowSubHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.siegeModeHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore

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

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISpottingIndicator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "EnabledType", 
    "ToggleType", 
    "getIndicatorTogglesByType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISpottingIndicator.EnabledType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISpottingIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISpottingIndicator.ToggleType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISpottingIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISpottingIndicator.getIndicatorTogglesByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISpottingIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.InputKeyMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT", 
    "IGNORE_RESULT", 
    "NO_HANDLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.indicators.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.indicators.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.indicators.MS_IN_SECOND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.PREDICTION_INDICATOR_MAX_ON_SCREEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "as_hideS", 
    "as_setPosition", 
    "as_setScreenSettingsS", 
    "as_setYawS", 
    "as_showS", 
    "destroy"
  ], 
  "bases": [
    "gui.Scaleform.flash_wrapper.Flash"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta.as_hideS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta.as_setPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posX, posY)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta.as_setScreenSettingsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scale, screenWidth, screenHeight)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta.as_setYawS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemIdx, yaw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta.as_showS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.battle.shared.indicators.SIEGE_MODE_CONSTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "HYDRAULIC_CHASSIS_TYPE", 
    "SIEGE_MODE_TYPES", 
    "TRACK_WITHIN_TRACK_TYPE", 
    "TURBOSHAFT_ENGINE_TYPE", 
    "TWIN_GUN_TYPE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SOUND

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "ALT_VOICES", 
    "AMBIENT", 
    "ARTY_SHOT_ALERT_SOUND", 
    "BASS_BOOST", 
    "CAPTURE_DEVICES", 
    "DETECTION_ALERT_SOUND", 
    "EFFECTS", 
    "GAME_EVENT_AMBIENT", 
    "GAME_EVENT_EFFECTS", 
    "GAME_EVENT_GUI", 
    "GAME_EVENT_MUSIC", 
    "GAME_EVENT_VEHICLES", 
    "GAME_EVENT_VOICE", 
    "GUI", 
    "LOW_QUALITY", 
    "MASTER", 
    "MASTER_TOGGLE", 
    "MUSIC", 
    "MUSIC_HANGAR", 
    "NATIONS_VOICES", 
    "NIGHT_MODE", 
    "PHYSICS_QUALITY", 
    "SOUND_DEVICE", 
    "SOUND_QUALITY", 
    "SOUND_QUALITY_VISIBLE", 
    "SOUND_SPEAKERS", 
    "SUBTITLES", 
    "VEHICLES", 
    "VOICE_NOTIFICATION", 
    "VOIP_ENABLE", 
    "VOIP_ENABLE_CHANNEL", 
    "VOIP_MASTER", 
    "VOIP_MASTER_FADE", 
    "VOIP_MIC", 
    "VOIP_SUPPORTED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_SiegeModeIndicator__createDevicesMap", 
    "_SiegeModeIndicator__getDeviceStateConverter", 
    "_SiegeModeIndicator__getDeviceStateLevel", 
    "_SiegeModeIndicator__getUIType", 
    "_SiegeModeIndicator__hasSiegeMode", 
    "_SiegeModeIndicator__hydraulicDeviceStateConverter", 
    "_SiegeModeIndicator__onBattleStarted", 
    "_SiegeModeIndicator__onCrosshairPositionChanged", 
    "_SiegeModeIndicator__onCrosshairViewChanged", 
    "_SiegeModeIndicator__onRadialMenuOpenChanged", 
    "_SiegeModeIndicator__onVehicleControlling", 
    "_SiegeModeIndicator__onVehicleStateUpdated", 
    "_SiegeModeIndicator__resetDevices", 
    "_SiegeModeIndicator__trackWithinTrackDeviceStateConverter", 
    "_SiegeModeIndicator__turboshaftDeviceStateConverter", 
    "_SiegeModeIndicator__twinGunVehicleDeviceStateConverter", 
    "_SiegeModeIndicator__updateContextAvailability", 
    "_SiegeModeIndicator__updateDestroyed", 
    "_SiegeModeIndicator__updateDevicesState", 
    "_SiegeModeIndicator__updateDevicesView", 
    "_SiegeModeIndicator__updateIndicatorView", 
    "_SiegeModeIndicator__updateRadialMenuOpened", 
    "_SiegeModeIndicator__updateSiegeState", 
    "_SiegeModeIndicator__updateVisibility", 
    "_dispose", 
    "_populate", 
    "sessionProvider", 
    "settingsCore"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SiegeModeIndicatorMeta.SiegeModeIndicatorMeta"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__createDevicesMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vTypeDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__getDeviceStateConverter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vTypeDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__getDeviceStateLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__getUIType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vTypeDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__hasSiegeMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vTypeDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__hydraulicDeviceStateConverter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (deviceName, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__onBattleStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__onCrosshairPositionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__onCrosshairViewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__onRadialMenuOpenChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__resetDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__trackWithinTrackDeviceStateConverter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (deviceName, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__turboshaftDeviceStateConverter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (deviceName, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__twinGunVehicleDeviceStateConverter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (deviceName, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateContextAvailability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateDevicesState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deviceName, _, realState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateDevicesView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateIndicatorView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateRadialMenuOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateSiegeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, siegeState, switchTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "as_setAutoSiegeModeStateS", 
    "as_setSiegeModeTypeS", 
    "as_setVisibleS", 
    "as_switchSiegeStateS", 
    "as_switchSiegeStateSnapshotS", 
    "as_updateDeviceStateS", 
    "as_updateLayoutS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta.as_setAutoSiegeModeStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, siegeState, moduleState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta.as_setSiegeModeTypeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta.as_setVisibleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta.as_switchSiegeStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime, leftTime, siegeState, moduleState, isSmooth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta.as_switchSiegeStateSnapshotS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, totalTime, leftTime, siegeState, moduleState, isSmooth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta.as_updateDeviceStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deviceName, deviceState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta.as_updateLayoutS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_SightPointerSpottedIndicator__SOUND_SPOTTED", 
    "_SightPointerSpottedIndicator__isEnabled", 
    "_SightPointerSpottedIndicator__toggle", 
    "_dispose", 
    "_populate", 
    "getIndicatorTogglesByType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SixthSenseMeta.SixthSenseMeta", 
    "gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicator"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator._SightPointerSpottedIndicator__isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator._SightPointerSpottedIndicator__toggle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible, force)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator.getIndicatorTogglesByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_SightPointerUnderScanningIndicator__SFX_WARNING_OFF", 
    "_SightPointerUnderScanningIndicator__SFX_WARNING_ON", 
    "_SightPointerUnderScanningIndicator__SFX_WARNING_STATE", 
    "_SightPointerUnderScanningIndicator__SFX_WARNING_STATE_OFF", 
    "_SightPointerUnderScanningIndicator__SFX_WARNING_STATE_ON", 
    "_SightPointerUnderScanningIndicator__isEnabled", 
    "_SightPointerUnderScanningIndicator__toggle", 
    "_dispose", 
    "_populate", 
    "getIndicatorTogglesByType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SixthSenseMeta.SixthSenseMeta", 
    "gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicator"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator._SightPointerUnderScanningIndicator__isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator._SightPointerUnderScanningIndicator__toggle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible, force)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator.getIndicatorTogglesByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_SixthSenseIndicator__onVehicleControlling", 
    "_SixthSenseIndicator__setBound", 
    "_SixthSenseIndicator__updateBinding", 
    "_dispose", 
    "_isSixthSenseEnabled", 
    "_populate", 
    "_sixthSense10sOriginalDispose", 
    "_sixthSense10sOriginalToggle", 
    "_sixthSenseToggle", 
    "getIndicatorTogglesByType", 
    "sessionProvider"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SixthSenseMeta.SixthSenseMeta", 
    "gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicator"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._SixthSenseIndicator__onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._SixthSenseIndicator__setBound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shouldBind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._SixthSenseIndicator__updateBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._isSixthSenseEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._sixthSense10sOriginalDispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._sixthSense10sOriginalToggle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible, force)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._sixthSenseToggle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, is_visible, force)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator.getIndicatorTogglesByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_hideS", 
    "as_showS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseMeta.as_hideS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, force)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseMeta"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseMeta.as_showS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseMeta"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_SixthSenseSound__onSettingsChanged", 
    "_SixthSenseSound__sessionProvider", 
    "_SixthSenseSound__settingsCore", 
    "_SixthSenseSound__updateSoundEvent", 
    "fini", 
    "init", 
    "play"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound._SixthSenseSound__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound._SixthSenseSound__updateSoundEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound"
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound.play

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SoftException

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

### gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_TargetDesignatorUnspottedIndicator__isEnabled", 
    "_TargetDesignatorUnspottedIndicator__toggle", 
    "_dispose", 
    "_populate", 
    "getIndicatorTogglesByType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SixthSenseMeta.SixthSenseMeta", 
    "gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicator"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator._TargetDesignatorUnspottedIndicator__isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator._TargetDesignatorUnspottedIndicator__toggle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible, force)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator.getIndicatorTogglesByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.VEHICLE_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.VehicleMechanicKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._AbstractMarkerVOBuilderFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "buildMarkerVO", 
    "getVOBuilder"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._AbstractMarkerVOBuilderFactory.buildMarkerVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._AbstractMarkerVOBuilderFactory"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._AbstractMarkerVOBuilderFactory.getVOBuilder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._AbstractMarkerVOBuilderFactory"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "remove", 
    "setPosition", 
    "setShape", 
    "setVisibility", 
    "track"
  ], 
  "bases": [
    "gui.Scaleform.flash_wrapper.Flash", 
    "gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator.setPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator.setShape

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shape)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator.setVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator.track

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DIRECT_ARTY_INDICATOR_MC_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

_root.artyDirectionalIndicatorMc

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DIRECT_INDICATOR_COMPONENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

WGDirectionIndicatorFlash

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DIRECT_INDICATOR_MC_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

_root.directionalIndicatorMc

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DIRECT_INDICATOR_SWF

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battleDirectionIndicatorApp.swf

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_BEGIN_ANIMATION_DURATION", 
    "_BEGIN_ANIMATION_FRAMES", 
    "_DAMAGE_INDICATOR_ANIMATION_DURATION", 
    "_DAMAGE_INDICATOR_COMPONENT", 
    "_DAMAGE_INDICATOR_FRAME_RATE", 
    "_DAMAGE_INDICATOR_MC_NAME", 
    "_DAMAGE_INDICATOR_SWF", 
    "_DAMAGE_INDICATOR_SWF_SIZE", 
    "_DAMAGE_INDICATOR_TOTAL_FRAMES", 
    "_DEFAULT_DAMAGE_INDICATOR_TYPE", 
    "_DamageIndicator__onCrosshairPositionChanged", 
    "_DamageIndicator__onCrosshairViewChanged", 
    "_DamageIndicator__setMarkersScale", 
    "_DamageIndicator__setUpVOBuilderFactoryAndUpdateMethod", 
    "_getIndicatorType", 
    "destroy", 
    "getBeginAnimationDuration", 
    "getDuration", 
    "getHitType", 
    "hideHitDirection", 
    "invalidateSettings", 
    "sessionProvider", 
    "settingsCore", 
    "showHitDirection"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta", 
    "gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator._DamageIndicator__onCrosshairPositionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posX, posY)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator._DamageIndicator__onCrosshairViewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator._DamageIndicator__setMarkersScale

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator._DamageIndicator__setUpVOBuilderFactoryAndUpdateMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indicatorType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator._getIndicatorType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator"
}

**Additional Topics:** Damage and Destruction

### gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator.getBeginAnimationDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator.getDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator.getHitType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator.hideHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator"
}

**Additional Topics:** Damage and Destruction

### gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator.invalidateSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator.showHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, hitData, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator"
}

**Additional Topics:** Damage and Destruction

### gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "remove", 
    "setDistance", 
    "setPosition", 
    "setShape", 
    "setVisibility", 
    "track"
  ], 
  "bases": [
    "gui.Scaleform.flash_wrapper.Flash", 
    "gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator.setDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, distance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator.setPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator.setShape

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shape)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator.setVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator.track

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicatorMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "setMessage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicatorMessage.setMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicatorMessage"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getCircleBackground", 
    "_getCritType", 
    "_getDamageLabel", 
    "_makeCritType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder._getCircleBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder._getCritType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder._getDamageLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder"
}

**Additional Topics:** Damage and Destruction

### gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder._makeCritType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (mask, isAlly)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getBackground", 
    "_getCircleBackground", 
    "_getDamageLabel", 
    "_getSizeType", 
    "_getTankType", 
    "buildVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder._getBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder._getCircleBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder._getDamageLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder._getSizeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hp, damage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder._getTankType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder.buildVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilderFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getVOBuilder"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.indicators._AbstractMarkerVOBuilderFactory"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilderFactory.getVOBuilder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilderFactory"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._MARKER_LARGE_SIZE_THRESHOLD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._MARKER_SIZE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LARGE", 
    "MEDIUM", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._MARKER_SMALL_SIZE_THRESHOLD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._MARKER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BLOCKED_DAMAGE", 
    "CRITICAL_DAMAGE", 
    "HP_ALLAY_DAMAGE", 
    "HP_DAMAGE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._MarkerData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_MarkerData__getMarkerType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._MarkerData._MarkerData__getMarkerType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (hitData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._MarkerData"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getBackground", 
    "_getIndicatorFrameRate", 
    "buildVO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder._getBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder._getIndicatorFrameRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder.buildVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_PREDICTION_INDICATOR_COMPONENT", 
    "_PREDICTION_INDICATOR_MAX_DUR", 
    "_PREDICTION_INDICATOR_MC_NAME", 
    "_PREDICTION_INDICATOR_SWF", 
    "_PREDICTION_INDICATOR_SWF_SIZE", 
    "_PredictionIndicator__onCrosshairPositionChanged", 
    "_PredictionIndicator__onCrosshairViewChanged", 
    "_PredictionIndicator__setMarkersScale", 
    "destroy", 
    "getBeginAnimationDuration", 
    "getDuration", 
    "getHitType", 
    "hideHitDirection", 
    "sessionProvider", 
    "settingsCore", 
    "showHitDirection"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta", 
    "gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator._PredictionIndicator__onCrosshairPositionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posX, posY)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator._PredictionIndicator__onCrosshairViewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator._PredictionIndicator__setMarkersScale

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator.getBeginAnimationDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator.getDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator.getHitType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator.hideHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator.showHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, hitData, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._SIEGE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEFAULT_MODE", 
    "DISABLED", 
    "ENABLED", 
    "PERSISTENT", 
    "PILLBOX_ENABLED", 
    "SIEGE_MODE", 
    "SWITCHING", 
    "SWITCHING_OFF", 
    "SWITCHING_ON", 
    "getMode", 
    "isEnabled", 
    "toString"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.indicators._SIEGE_STATE.getMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._SIEGE_STATE"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._SIEGE_STATE.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._SIEGE_STATE"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._SIEGE_STATE.toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, siegeState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._SIEGE_STATE"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._StandardMarkerVOBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getBackground"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._StandardMarkerVOBuilder._getBackground

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._StandardMarkerVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._StandardMarkerVOBuilderFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getVOBuilder"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.indicators._AbstractMarkerVOBuilderFactory"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._StandardMarkerVOBuilderFactory.getVOBuilder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._StandardMarkerVOBuilderFactory"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.bindSpottingIndicator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (indicator)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.indicators.createDamageIndicator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.indicators.createDirectIndicator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (swf=battleDirectionIndicatorApp.swf, mcName=_root.directionalIndicatorMc)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.indicators.createPredictionIndicator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.indicators.critsParserGenerator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mask)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.indicators.hasVehicleDescrMechanic

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.battle.shared.indicators.unbindSpottingIndicator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (indicator)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.indicators.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.indicators.DAMAGE_INDICATOR - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.Flash - **INHERITS** -> gui.Scaleform.flash_wrapper.FlashComponentWrapper (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator - **INHERITS** -> gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator._PredictionIndicator__onCrosshairPositionChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator.showHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator.getDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator.getHitType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator._PredictionIndicator__setMarkersScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator._PredictionIndicator__onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator.getBeginAnimationDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator.hideHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._MarkerData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._MarkerData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._MarkerData._MarkerData__getMarkerType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicatorMessage - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicatorMessage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicatorMessage.setMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilderFactory - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.indicators._AbstractMarkerVOBuilderFactory (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilderFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilderFactory.getVOBuilder (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._MARKER_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators - **IMPORTS** -> SCALEFORM (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator - **INHERITS** -> gui.Scaleform.flash_wrapper.Flash (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator.track (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator.setVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator.setPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator.setShape (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.DAMAGE_INDICATOR_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder.buildVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder._getBackground (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder._getIndicatorFrameRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta.as_switchSiegeStateSnapshotS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta.as_setSiegeModeTypeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta.as_switchSiegeStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta.as_setAutoSiegeModeStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta.as_updateLayoutS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta.as_setVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta.as_updateDeviceStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator - **INHERITS** -> gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator._getIndicatorType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator.showHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator.getDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator.getHitType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator._DamageIndicator__setMarkersScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator._DamageIndicator__onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator._DamageIndicator__onCrosshairPositionChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator.invalidateSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator.getBeginAnimationDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator._DamageIndicator__setUpVOBuilderFactoryAndUpdateMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator.hideHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.efficiencyribbons (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.getRewardWindowBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.chat_shortcuts (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.getRewardWindowHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.chat_example (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.getRewardWindowDescText (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.getRewardWindowSubHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.siegeModeHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SIEGE_MODE_CONSTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator - **INHERITS** -> gui.Scaleform.daapi.view.meta.SixthSenseMeta.SixthSenseMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator - **INHERITS** -> gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicator (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator._SightPointerSpottedIndicator__toggle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator.getIndicatorTogglesByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator._SightPointerSpottedIndicator__isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator - **INHERITS** -> gui.Scaleform.daapi.view.meta.SixthSenseMeta.SixthSenseMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator - **INHERITS** -> gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicator (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator._TargetDesignatorUnspottedIndicator__toggle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator._TargetDesignatorUnspottedIndicator__isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator.getIndicatorTogglesByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta - **INHERITS** -> gui.Scaleform.flash_wrapper.Flash (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.as_updateSettingsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.as_showStandardS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.as_hideS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.as_setPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.as_setScreenSettingsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.as_showExtendedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.as_setYawS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.DAMAGEINDICATOR - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator - **INHERITS** -> gui.Scaleform.daapi.view.meta.SixthSenseMeta.SixthSenseMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator - **INHERITS** -> gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicator (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator._SightPointerUnderScanningIndicator__toggle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator.getIndicatorTogglesByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator._SightPointerUnderScanningIndicator__isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._AbstractMarkerVOBuilderFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._AbstractMarkerVOBuilderFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._AbstractMarkerVOBuilderFactory.getVOBuilder (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._AbstractMarkerVOBuilderFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._AbstractMarkerVOBuilderFactory.buildMarkerVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator - **INHERITS** -> gui.Scaleform.flash_wrapper.Flash (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator.track (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator.setVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator.setDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator.setPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator.setShape (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISpottingIndicator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISpottingIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.ISpottingIndicator.getIndicatorTogglesByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISpottingIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.ISpottingIndicator.ToggleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISpottingIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.ISpottingIndicator.EnabledType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.CROSSHAIR_VIEW_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.SOUND - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseMeta.as_hideS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseMeta.as_showS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound.play (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound._SixthSenseSound__updateSoundEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound._SixthSenseSound__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators - **IMPORTS** -> GUI (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.indicators - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.indicators - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.indicators.InputKeyMode - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._SIEGE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._SIEGE_STATE.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._SIEGE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._SIEGE_STATE.getMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._SIEGE_STATE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._SIEGE_STATE.toString (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.getDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.showHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.invalidateSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.getHitType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.getBeginAnimationDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.hideHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._StandardMarkerVOBuilderFactory - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.indicators._AbstractMarkerVOBuilderFactory (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._StandardMarkerVOBuilderFactory - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._StandardMarkerVOBuilderFactory.getVOBuilder (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder._getTankType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder._getCircleBackground (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder._getSizeType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder._getBackground (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder._getDamageLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder.buildVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._MARKER_SIZE_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator - **INHERITS** -> gui.Scaleform.daapi.view.meta.SixthSenseMeta.SixthSenseMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator - **INHERITS** -> gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicator (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._sixthSenseToggle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator.getIndicatorTogglesByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._SixthSenseIndicator__onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._sixthSense10sOriginalDispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._SixthSenseIndicator__setBound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._sixthSense10sOriginalToggle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._SixthSenseIndicator__updateBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._isSixthSenseEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.GRAPHICS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.GRAPHICS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.GRAPHICS.getColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.GRAPHICS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.GRAPHICS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.GRAPHICS.getScreenConstants (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.HitType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.HitType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.HitType._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._StandardMarkerVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._StandardMarkerVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._StandardMarkerVOBuilder._getBackground (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator - **INHERITS** -> gui.Scaleform.daapi.view.meta.SiegeModeIndicatorMeta.SiegeModeIndicatorMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__getDeviceStateConverter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__onCrosshairPositionChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateContextAvailability (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateSiegeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__onBattleStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__getUIType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__hydraulicDeviceStateConverter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__onRadialMenuOpenChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__createDevicesMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateDevicesView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateDevicesState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__twinGunVehicleDeviceStateConverter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__hasSiegeMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__getDeviceStateLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__turboshaftDeviceStateConverter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__resetDevices (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__trackWithinTrackDeviceStateConverter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateDestroyed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateIndicatorView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateRadialMenuOpened (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator.setDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator.track (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator.setPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator.setShape (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder._getCritType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder._getDamageLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder._makeCritType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder._getCircleBackground (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta - **INHERITS** -> gui.Scaleform.flash_wrapper.Flash (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta.as_hideS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta.as_showS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta.as_setPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta.as_setScreenSettingsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta.as_setYawS (Runtime class dictionary)