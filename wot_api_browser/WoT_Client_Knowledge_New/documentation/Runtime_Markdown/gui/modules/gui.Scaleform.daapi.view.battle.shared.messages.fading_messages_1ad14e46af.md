# gui.Scaleform.daapi.view.battle.shared.messages.fading_messages

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.messages.fading_messages
- **Objects:** 96
- **Updated:** 2026-12-02 11:00:49

## Objects

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/fading_messages.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "BATTLE_MESSAGES_CONSTS", 
    "BattleMessageListMeta", 
    "FadingMessages", 
    "GRAPHICS", 
    "IBattleSessionProvider", 
    "ISettingsCore", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "SoftException", 
    "_COLOR_TO_METHOD", 
    "_EXTRA_COLOR_FORMAT", 
    "_MESSAGES_SETTINGS_PATH", 
    "absolute_import", 
    "dependency", 
    "messages_panel_reader", 
    "operator", 
    "sf_battle"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BATTLE_MESSAGES_CONSTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ADD_IN_BLACKLIST", 
    "BLACK_MESSAGE_RENDERER", 
    "COLOR_GOLD", 
    "COLOR_GREEN", 
    "COLOR_PURPLE", 
    "COLOR_RED", 
    "COLOR_SELF", 
    "COLOR_YELLOW", 
    "GREEN_MESSAGE_RENDERER", 
    "LIST_DIRECTION_DOWN", 
    "LIST_DIRECTION_UP", 
    "RED_MESSAGE_RENDERER", 
    "REMOVE_FROM_BLACKLIST", 
    "SELF_MESSAGE_RENDERER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "as_clearS", 
    "as_refreshS", 
    "as_setCrosshairLayoutS", 
    "as_setupListS", 
    "as_showGoldMessageS", 
    "as_showGreenMessageS", 
    "as_showPurpleMessageS", 
    "as_showRedMessageS", 
    "as_showSelfMessageS", 
    "as_showYellowMessageS", 
    "onRefreshComplete"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta.as_clearS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta.as_refreshS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta.as_setCrosshairLayoutS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, y, viewId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta.as_setupListS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta.as_showGoldMessageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta.as_showGreenMessageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta.as_showPurpleMessageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta.as_showRedMessageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta.as_showSelfMessageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta.as_showYellowMessageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta.onRefreshComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_FadingMessages__doShowMessage", 
    "_FadingMessages__formatEntitiesEx", 
    "_FadingMessages__onSettingsChanged", 
    "_addGameListeners", 
    "_dispose", 
    "_populate", 
    "_removeGameListeners", 
    "app", 
    "clear", 
    "getStyles", 
    "messages", 
    "objs", 
    "sessionProvider", 
    "setSettingFile", 
    "settingsCore", 
    "showMessage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BattleMessageListMeta.BattleMessageListMeta"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages._FadingMessages__doShowMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages._FadingMessages__formatEntitiesEx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages._FadingMessages__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages._addGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages._removeGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages.getStyles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages.messages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages.setSettingFile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mFile)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages.showMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.GRAPHICS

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

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.GRAPHICS.getColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.GRAPHICS"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.GRAPHICS.getCustomColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.GRAPHICS"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.GRAPHICS.getScreenConstants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.GRAPHICS"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore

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

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.SoftException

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

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages._EXTRA_COLOR_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

<font color="#{0:02X}{1:02X}{2:02X}">{3:>s}</font>

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages._MESSAGES_SETTINGS_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.sf_battle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.app_loader.decorators.app_getter"
  ]
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages - **INHERITS** -> gui.Scaleform.daapi.view.meta.BattleMessageListMeta.BattleMessageListMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages.setSettingFile (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages.messages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages.app (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages._removeGameListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages._FadingMessages__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages._FadingMessages__doShowMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages._addGameListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages.showMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages._FadingMessages__formatEntitiesEx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.sf_battle - **INHERITS** -> gui.app_loader.decorators.app_getter (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta.as_clearS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta.as_refreshS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta.as_showGreenMessageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta.as_setCrosshairLayoutS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta.as_showGoldMessageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta.as_showPurpleMessageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta.as_setupListS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta.as_showYellowMessageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta.onRefreshComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta.as_showRedMessageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BattleMessageListMeta.as_showSelfMessageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.GRAPHICS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.GRAPHICS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.GRAPHICS.getColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.GRAPHICS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.GRAPHICS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.GRAPHICS.getScreenConstants (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages - **IMPORTS** -> gui.doc_loaders.messages_panel_reader (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.BATTLE_MESSAGES_CONSTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)