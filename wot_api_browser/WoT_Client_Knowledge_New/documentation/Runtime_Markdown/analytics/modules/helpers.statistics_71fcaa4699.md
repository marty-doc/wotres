# helpers.statistics

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/helpers.statistics
- **Objects:** 190
- **Updated:** 2026-12-02 11:18:20

## Objects

### helpers.statistics

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/statistics.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BigWorld", 
    "GRAPHICS", 
    "HANGAR_LOADING_STATE", 
    "HARDWARE_SCORE_PARAMS", 
    "IBattleSessionProvider", 
    "IConnectionManager", 
    "IGameSessionController", 
    "IHangarSpace", 
    "INVALID_CLIENT_STATS", 
    "ISettingsCore", 
    "IStatisticsCollector", 
    "LOG_DEBUG", 
    "LOG_NOTE", 
    "ResMgr", 
    "SOUND", 
    "STATISTICS_VERSION", 
    "Settings", 
    "Sound", 
    "SoundPhysicsQuality", 
    "StatisticsCollector", 
    "_HANGAR_LOADING_STATES", 
    "_HANGAR_LOADING_STATES_IDS", 
    "_HANGAR_LOADING_STATES_PREFIX", 
    "_IMPORTANT_GRAPHICS_SETTINGS_SET", 
    "_NEW_CUSTOM_PRESET_IDX", 
    "_OLD_CUSTOM_PRESET_IDX", 
    "_OTHER_GRAPHICS_SETTINGS_SET", 
    "_STATISTICS_STATE", 
    "_VIDEO_MODE_SIZE_CHANGE_SET", 
    "absolute_import", 
    "dependency", 
    "getClientPeripheryID", 
    "getGraphicsEngineValue", 
    "isPlayerAvatar", 
    "monitor_settings", 
    "round_py2_style_int"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics.ARENA_PERIOD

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.statistics.GRAPHICS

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

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.statistics.GRAPHICS.getColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.GRAPHICS"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering, Resources and Configuration, XML and Game Configuration

### helpers.statistics.GRAPHICS.getCustomColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.GRAPHICS"
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering, Resources and Configuration, XML and Game Configuration

### helpers.statistics.GRAPHICS.getScreenConstants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.GRAPHICS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Graphics and Rendering

### helpers.statistics.HANGAR_LOADING_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CONNECTED", 
    "COUNT", 
    "DISCONNECTED", 
    "FINISH_LOADING_SPACE", 
    "FINISH_LOADING_TUTORIAL", 
    "FINISH_LOADING_VEHICLE", 
    "HANGAR_READY", 
    "HANGAR_UI_READY", 
    "LOGIN", 
    "QUESTS_SYNC", 
    "SHOW_GUI", 
    "START_LOADING_SPACE", 
    "START_LOADING_TUTORIAL", 
    "START_LOADING_VEHICLE", 
    "TRAINING_UI_READY", 
    "USER_SERVER_SETTINGS_SYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### helpers.statistics.HARDWARE_SCORE_PARAMS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "MAX_PARAMS", 
    "PARAM_CPU_CORES", 
    "PARAM_CPU_SCORE", 
    "PARAM_GPU_MEMORY", 
    "PARAM_GPU_SCORE", 
    "PARAM_GPU_SHARED", 
    "PARAM_RAM", 
    "PARAM_VIRTUAL_MEMORY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.statistics.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.statistics.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### helpers.statistics.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### helpers.statistics.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.statistics.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.statistics.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.statistics.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.statistics.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.statistics.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.statistics.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.statistics.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Social Features and Communication

### helpers.statistics.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input, Social Features and Communication

### helpers.statistics.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### helpers.statistics.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.statistics.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### helpers.statistics.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.statistics.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### helpers.statistics.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### helpers.statistics.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.statistics.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### helpers.statistics.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.statistics.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### helpers.statistics.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### helpers.statistics.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### helpers.statistics.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.statistics.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.statistics.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### helpers.statistics.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.statistics.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### helpers.statistics.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.statistics.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### helpers.statistics.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### helpers.statistics.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### helpers.statistics.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### helpers.statistics.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### helpers.statistics.IConnectionManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### helpers.statistics.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### helpers.statistics.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### helpers.statistics.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### helpers.statistics.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### helpers.statistics.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### helpers.statistics.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### helpers.statistics.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### helpers.statistics.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### helpers.statistics.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### helpers.statistics.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### helpers.statistics.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### helpers.statistics.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### helpers.statistics.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### helpers.statistics.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### helpers.statistics.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### helpers.statistics.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### helpers.statistics.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols, Graphics and Rendering

### helpers.statistics.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### helpers.statistics.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### helpers.statistics.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### helpers.statistics.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### helpers.statistics.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### helpers.statistics.IGameSessionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### helpers.statistics.IGameSessionController.battlesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IGameSessionController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### helpers.statistics.IGameSessionController.getCurfewBlockTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### helpers.statistics.IGameSessionController.getDailyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### helpers.statistics.IGameSessionController.getKickAtTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### helpers.statistics.IGameSessionController.getParentControlNotificationMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### helpers.statistics.IGameSessionController.getWeeklyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### helpers.statistics.IGameSessionController.incBattlesCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IGameSessionController"
}

### helpers.statistics.IGameSessionController.isAdult

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### helpers.statistics.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### helpers.statistics.IGameSessionController.isParentControlActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### helpers.statistics.IGameSessionController.isParentControlEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### helpers.statistics.IGameSessionController.isPlayTimeBlock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### helpers.statistics.IGameSessionController.isPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### helpers.statistics.IGameSessionController.isSessionStartedThisDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### helpers.statistics.IGameSessionController.lastBanMsg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### helpers.statistics.IGameSessionController.privateMessagesRestrictionReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### helpers.statistics.IGameSessionController.sessionDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### helpers.statistics.IGameSessionController.sessionStartedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IGameSessionController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### helpers.statistics.IHangarSpace

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### helpers.statistics.IHangarSpace.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Hangar and Garage

### helpers.statistics.IHangarSpace.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, areaId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### helpers.statistics.IHangarSpace.getCentralPointForArea

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### helpers.statistics.IHangarSpace.getVehicleEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Hangar and Garage

### helpers.statistics.IHangarSpace.getVehicleEntityAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Vehicle Customization, Equipment and Consumables

### helpers.statistics.IHangarSpace.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### helpers.statistics.IHangarSpace.inited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### helpers.statistics.IHangarSpace.isCursorOver3DScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### helpers.statistics.IHangarSpace.isModelLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### helpers.statistics.IHangarSpace.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Store and Purchases

### helpers.statistics.IHangarSpace.isSelectionEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### helpers.statistics.IHangarSpace.lockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### helpers.statistics.IHangarSpace.onPremiumChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPremium, attrs, premiumExpiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Store and Purchases

### helpers.statistics.IHangarSpace.refreshSpace

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### helpers.statistics.IHangarSpace.removeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### helpers.statistics.IHangarSpace.resetLastUpdatedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### helpers.statistics.IHangarSpace.setSelectionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### helpers.statistics.IHangarSpace.space

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### helpers.statistics.IHangarSpace.spaceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** BigWorld Engine, Equipment and Consumables, Hangar and Garage

### helpers.statistics.IHangarSpace.spaceInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### helpers.statistics.IHangarSpace.spaceLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### helpers.statistics.IHangarSpace.spacePath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Hangar and Garage

### helpers.statistics.IHangarSpace.startToUpdateVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### helpers.statistics.IHangarSpace.unlockVehicleSelectable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### helpers.statistics.IHangarSpace.updateAnchorsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### helpers.statistics.IHangarSpace.updatePreviewVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### helpers.statistics.IHangarSpace.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### helpers.statistics.IHangarSpace.updateVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage, Python API and Object Model

### helpers.statistics.IHangarSpace.updateVehicleOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### helpers.statistics.IHangarSpace.videoCameraController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Hangar and Garage

### helpers.statistics.IHangarSpace.visibilityMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IHangarSpace"
}

**Additional Topics:** Detection and Visibility, Equipment and Consumables, Hangar and Garage

### helpers.statistics.INVALID_CLIENT_STATS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CLIENT_DEATH", 
    "CLIENT_DRR_SCALE_CHANGED", 
    "CLIENT_FOCUS_LOST", 
    "CLIENT_GS_MAJOR_CHANGED", 
    "CLIENT_GS_MINOR_CHANGED", 
    "CLIENT_RESOLUTION_CHANGED", 
    "CLIENT_STRAIGHT_INTO_BATTLE", 
    "CLIENT_WM_CHANGED", 
    "OK"
  ], 
  "bases": []
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### helpers.statistics.ISettingsCore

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### helpers.statistics.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### helpers.statistics.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### helpers.statistics.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### helpers.statistics.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### helpers.statistics.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### helpers.statistics.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### helpers.statistics.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### helpers.statistics.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### helpers.statistics.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### helpers.statistics.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### helpers.statistics.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### helpers.statistics.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### helpers.statistics.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### helpers.statistics.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### helpers.statistics.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### helpers.statistics.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### helpers.statistics.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### helpers.statistics.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### helpers.statistics.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### helpers.statistics.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### helpers.statistics.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### helpers.statistics.IStatisticsCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "fini", 
    "getSessionData", 
    "getStatistics", 
    "init", 
    "needCollectSessionData", 
    "needCollectSystemData", 
    "noteHangarLoadingState", 
    "noteLastArenaData", 
    "reset", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics.IStatisticsCollector.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IStatisticsCollector"
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics.IStatisticsCollector.getSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IStatisticsCollector"
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics.IStatisticsCollector.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IStatisticsCollector"
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics.IStatisticsCollector.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IStatisticsCollector"
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics.IStatisticsCollector.needCollectSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IStatisticsCollector"
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics.IStatisticsCollector.needCollectSystemData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IStatisticsCollector"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### helpers.statistics.IStatisticsCollector.noteHangarLoadingState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IStatisticsCollector"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### helpers.statistics.IStatisticsCollector.noteLastArenaData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IStatisticsCollector"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.statistics.IStatisticsCollector.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IStatisticsCollector"
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics.IStatisticsCollector.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IStatisticsCollector"
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics.IStatisticsCollector.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.IStatisticsCollector"
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics.IStatisticsCollector.update

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.IStatisticsCollector"
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### helpers.statistics.LOG_NOTE

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics.SOUND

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

**Additional Topics:** Sound and Audio, Equipment and Consumables

### helpers.statistics.STATISTICS_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0.2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics.SoundPhysicsQuality

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DISABLE", 
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "ORDER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Vehicle Physics and Movement

### helpers.statistics.StatisticsCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_StatisticsCollector__getPresetIdx", 
    "_StatisticsCollector__getSessionData", 
    "_StatisticsCollector__getSystemData", 
    "_StatisticsCollector__onClientDisconnected", 
    "_StatisticsCollector__onDRRChanged", 
    "_StatisticsCollector__onHangarSpaceLoaded", 
    "_StatisticsCollector__onSettingsChanged", 
    "_StatisticsCollector__updateBattle", 
    "_StatisticsCollector__updateIdle", 
    "_StatisticsCollector__updatePrebattle", 
    "connectionMgr", 
    "fini", 
    "gameSession", 
    "getSessionData", 
    "getStatistics", 
    "hangarSpace", 
    "init", 
    "needCollectSessionData", 
    "needCollectSystemData", 
    "noteHangarLoadingState", 
    "noteLastArenaData", 
    "reset", 
    "sessionProvider", 
    "settingsCore", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "skeletons.helpers.statistics.IStatisticsCollector"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics.StatisticsCollector._StatisticsCollector__getPresetIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics.StatisticsCollector._StatisticsCollector__getSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statisticsDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics.StatisticsCollector._StatisticsCollector__getSystemData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statisticsDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### helpers.statistics.StatisticsCollector._StatisticsCollector__onClientDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### helpers.statistics.StatisticsCollector._StatisticsCollector__onDRRChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics.StatisticsCollector._StatisticsCollector__onHangarSpaceLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### helpers.statistics.StatisticsCollector._StatisticsCollector__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### helpers.statistics.StatisticsCollector._StatisticsCollector__updateBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.statistics.StatisticsCollector._StatisticsCollector__updateIdle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics.StatisticsCollector._StatisticsCollector__updatePrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.statistics.StatisticsCollector.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics.StatisticsCollector.getSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics.StatisticsCollector.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics.StatisticsCollector.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics.StatisticsCollector.needCollectSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics.StatisticsCollector.needCollectSystemData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### helpers.statistics.StatisticsCollector.noteHangarLoadingState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### helpers.statistics.StatisticsCollector.noteLastArenaData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### helpers.statistics.StatisticsCollector.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics.StatisticsCollector.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics.StatisticsCollector.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.statistics.StatisticsCollector"
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics.StatisticsCollector.update

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.statistics.StatisticsCollector"
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics._HANGAR_LOADING_STATES_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

HANGAR LOADING STATE

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### helpers.statistics._NEW_CUSTOM_PRESET_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics._OLD_CUSTOM_PRESET_IDX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics._STATISTICS_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "IN_PROGRESS", 
    "STARTED", 
    "STOPPED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### helpers.statistics.getClientPeripheryID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### helpers.statistics.getGraphicsEngineValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Graphics and Rendering

### helpers.statistics.isPlayerAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### helpers.statistics.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

## Relationships

- helpers.statistics - **IMPORTS** -> Sound (Runtime module namespace reference)
- helpers.statistics.SOUND - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- helpers.statistics - **IMPORTS** -> gui.shared.utils.monitor_settings (Runtime module namespace reference)
- helpers.statistics.IStatisticsCollector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.statistics.IStatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.IStatisticsCollector.needCollectSystemData (Runtime class dictionary)
- helpers.statistics.IStatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.IStatisticsCollector.reset (Runtime class dictionary)
- helpers.statistics.IStatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.IStatisticsCollector.getStatistics (Runtime class dictionary)
- helpers.statistics.IStatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.IStatisticsCollector.stop (Runtime class dictionary)
- helpers.statistics.IStatisticsCollector - **DECLARES_PROPERTY** -> helpers.statistics.IStatisticsCollector.update (Runtime property descriptor)
- helpers.statistics.IStatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.IStatisticsCollector.getSessionData (Runtime class dictionary)
- helpers.statistics.IStatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.IStatisticsCollector.fini (Runtime class dictionary)
- helpers.statistics.IStatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.IStatisticsCollector.start (Runtime class dictionary)
- helpers.statistics.IStatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.IStatisticsCollector.init (Runtime class dictionary)
- helpers.statistics.IStatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.IStatisticsCollector.noteHangarLoadingState (Runtime class dictionary)
- helpers.statistics.IStatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.IStatisticsCollector.noteLastArenaData (Runtime class dictionary)
- helpers.statistics.IStatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.IStatisticsCollector.needCollectSessionData (Runtime class dictionary)
- helpers.statistics.HANGAR_LOADING_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.statistics - **IMPORTS** -> Settings (Runtime module namespace reference)
- helpers.statistics.GRAPHICS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- helpers.statistics.GRAPHICS - **DECLARES_METHOD** -> helpers.statistics.GRAPHICS.getColorSettings (Runtime class dictionary)
- helpers.statistics.GRAPHICS - **DECLARES_METHOD** -> helpers.statistics.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- helpers.statistics.GRAPHICS - **DECLARES_METHOD** -> helpers.statistics.GRAPHICS.getScreenConstants (Runtime class dictionary)
- helpers.statistics._STATISTICS_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.statistics.HARDWARE_SCORE_PARAMS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.statistics.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.statistics.IConnectionManager - **DECLARES_METHOD** -> helpers.statistics.IConnectionManager.initiateConnection (Runtime class dictionary)
- helpers.statistics.IConnectionManager - **DECLARES_METHOD** -> helpers.statistics.IConnectionManager.isConnected (Runtime class dictionary)
- helpers.statistics.IConnectionManager - **DECLARES_PROPERTY** -> helpers.statistics.IConnectionManager.serverUserName (Runtime property descriptor)
- helpers.statistics.IConnectionManager - **DECLARES_METHOD** -> helpers.statistics.IConnectionManager.setLastLogin (Runtime class dictionary)
- helpers.statistics.IConnectionManager - **DECLARES_PROPERTY** -> helpers.statistics.IConnectionManager.connectionMethod (Runtime property descriptor)
- helpers.statistics.IConnectionManager - **DECLARES_METHOD** -> helpers.statistics.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- helpers.statistics.IConnectionManager - **DECLARES_PROPERTY** -> helpers.statistics.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- helpers.statistics.IConnectionManager - **DECLARES_PROPERTY** -> helpers.statistics.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- helpers.statistics.IConnectionManager - **DECLARES_METHOD** -> helpers.statistics.IConnectionManager.isDisconnected (Runtime class dictionary)
- helpers.statistics.IConnectionManager - **DECLARES_PROPERTY** -> helpers.statistics.IConnectionManager.areaID (Runtime property descriptor)
- helpers.statistics.IConnectionManager - **DECLARES_PROPERTY** -> helpers.statistics.IConnectionManager.loginName (Runtime property descriptor)
- helpers.statistics.IConnectionManager - **DECLARES_METHOD** -> helpers.statistics.IConnectionManager.disconnect (Runtime class dictionary)
- helpers.statistics.IConnectionManager - **DECLARES_METHOD** -> helpers.statistics.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- helpers.statistics.IConnectionManager - **DECLARES_PROPERTY** -> helpers.statistics.IConnectionManager.url (Runtime property descriptor)
- helpers.statistics.IConnectionManager - **DECLARES_METHOD** -> helpers.statistics.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- helpers.statistics.IConnectionManager - **DECLARES_PROPERTY** -> helpers.statistics.IConnectionManager.lastLoginName (Runtime property descriptor)
- helpers.statistics.IConnectionManager - **DECLARES_PROPERTY** -> helpers.statistics.IConnectionManager.availableHosts (Runtime property descriptor)
- helpers.statistics.IConnectionManager - **DECLARES_METHOD** -> helpers.statistics.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- helpers.statistics.IConnectionManager - **DECLARES_PROPERTY** -> helpers.statistics.IConnectionManager.databaseID (Runtime property descriptor)
- helpers.statistics.IConnectionManager - **DECLARES_METHOD** -> helpers.statistics.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- helpers.statistics.IConnectionManager - **DECLARES_PROPERTY** -> helpers.statistics.IConnectionManager.peripheryID (Runtime property descriptor)
- helpers.statistics.IConnectionManager - **DECLARES_METHOD** -> helpers.statistics.IConnectionManager.isStandalone (Runtime class dictionary)
- helpers.statistics.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.statistics.ISettingsCore - **DECLARES_METHOD** -> helpers.statistics.ISettingsCore.clearStorages (Runtime class dictionary)
- helpers.statistics.ISettingsCore - **DECLARES_PROPERTY** -> helpers.statistics.ISettingsCore.isReady (Runtime property descriptor)
- helpers.statistics.ISettingsCore - **DECLARES_METHOD** -> helpers.statistics.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- helpers.statistics.ISettingsCore - **DECLARES_METHOD** -> helpers.statistics.ISettingsCore.revertSettings (Runtime class dictionary)
- helpers.statistics.ISettingsCore - **DECLARES_METHOD** -> helpers.statistics.ISettingsCore.applySetting (Runtime class dictionary)
- helpers.statistics.ISettingsCore - **DECLARES_METHOD** -> helpers.statistics.ISettingsCore.fini (Runtime class dictionary)
- helpers.statistics.ISettingsCore - **DECLARES_METHOD** -> helpers.statistics.ISettingsCore.applyStorages (Runtime class dictionary)
- helpers.statistics.ISettingsCore - **DECLARES_PROPERTY** -> helpers.statistics.ISettingsCore.interfaceScale (Runtime property descriptor)
- helpers.statistics.ISettingsCore - **DECLARES_METHOD** -> helpers.statistics.ISettingsCore.packSettings (Runtime class dictionary)
- helpers.statistics.ISettingsCore - **DECLARES_METHOD** -> helpers.statistics.ISettingsCore.isSettingChanged (Runtime class dictionary)
- helpers.statistics.ISettingsCore - **DECLARES_METHOD** -> helpers.statistics.ISettingsCore.clear (Runtime class dictionary)
- helpers.statistics.ISettingsCore - **DECLARES_PROPERTY** -> helpers.statistics.ISettingsCore.serverSettings (Runtime property descriptor)
- helpers.statistics.ISettingsCore - **DECLARES_METHOD** -> helpers.statistics.ISettingsCore.init (Runtime class dictionary)
- helpers.statistics.ISettingsCore - **DECLARES_METHOD** -> helpers.statistics.ISettingsCore.previewSetting (Runtime class dictionary)
- helpers.statistics.ISettingsCore - **DECLARES_METHOD** -> helpers.statistics.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- helpers.statistics.ISettingsCore - **DECLARES_METHOD** -> helpers.statistics.ISettingsCore.getSetting (Runtime class dictionary)
- helpers.statistics.ISettingsCore - **DECLARES_METHOD** -> helpers.statistics.ISettingsCore.getApplyMethod (Runtime class dictionary)
- helpers.statistics.ISettingsCore - **DECLARES_PROPERTY** -> helpers.statistics.ISettingsCore.storages (Runtime property descriptor)
- helpers.statistics.ISettingsCore - **DECLARES_PROPERTY** -> helpers.statistics.ISettingsCore.options (Runtime property descriptor)
- helpers.statistics.ISettingsCore - **DECLARES_METHOD** -> helpers.statistics.ISettingsCore.applySettings (Runtime class dictionary)
- helpers.statistics.ISettingsCore - **DECLARES_METHOD** -> helpers.statistics.ISettingsCore.confirmChanges (Runtime class dictionary)
- helpers.statistics.SoundPhysicsQuality - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- helpers.statistics.IGameSessionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- helpers.statistics.IGameSessionController - **DECLARES_PROPERTY** -> helpers.statistics.IGameSessionController.sessionDuration (Runtime property descriptor)
- helpers.statistics.IGameSessionController - **DECLARES_METHOD** -> helpers.statistics.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- helpers.statistics.IGameSessionController - **DECLARES_PROPERTY** -> helpers.statistics.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- helpers.statistics.IGameSessionController - **DECLARES_PROPERTY** -> helpers.statistics.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- helpers.statistics.IGameSessionController - **DECLARES_PROPERTY** -> helpers.statistics.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- helpers.statistics.IGameSessionController - **DECLARES_METHOD** -> helpers.statistics.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- helpers.statistics.IGameSessionController - **DECLARES_METHOD** -> helpers.statistics.IGameSessionController.getKickAtTime (Runtime class dictionary)
- helpers.statistics.IGameSessionController - **DECLARES_METHOD** -> helpers.statistics.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- helpers.statistics.IGameSessionController - **DECLARES_METHOD** -> helpers.statistics.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- helpers.statistics.IGameSessionController - **DECLARES_PROPERTY** -> helpers.statistics.IGameSessionController.isParentControlActive (Runtime property descriptor)
- helpers.statistics.IGameSessionController - **DECLARES_METHOD** -> helpers.statistics.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- helpers.statistics.IGameSessionController - **DECLARES_PROPERTY** -> helpers.statistics.IGameSessionController.battlesCount (Runtime property descriptor)
- helpers.statistics.IGameSessionController - **DECLARES_PROPERTY** -> helpers.statistics.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- helpers.statistics.IGameSessionController - **DECLARES_PROPERTY** -> helpers.statistics.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- helpers.statistics.IGameSessionController - **DECLARES_PROPERTY** -> helpers.statistics.IGameSessionController.lastBanMsg (Runtime property descriptor)
- helpers.statistics.IGameSessionController - **DECLARES_METHOD** -> helpers.statistics.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- helpers.statistics.IGameSessionController - **DECLARES_PROPERTY** -> helpers.statistics.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- helpers.statistics.IGameSessionController - **DECLARES_PROPERTY** -> helpers.statistics.IGameSessionController.isAdult (Runtime property descriptor)
- helpers.statistics - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- helpers.statistics - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- helpers.statistics.IHangarSpace - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.statistics.IHangarSpace - **DECLARES_METHOD** -> helpers.statistics.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- helpers.statistics.IHangarSpace - **DECLARES_METHOD** -> helpers.statistics.IHangarSpace.getAnchorParams (Runtime class dictionary)
- helpers.statistics.IHangarSpace - **DECLARES_METHOD** -> helpers.statistics.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- helpers.statistics.IHangarSpace - **DECLARES_METHOD** -> helpers.statistics.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- helpers.statistics.IHangarSpace - **DECLARES_PROPERTY** -> helpers.statistics.IHangarSpace.isModelLoaded (Runtime property descriptor)
- helpers.statistics.IHangarSpace - **DECLARES_METHOD** -> helpers.statistics.IHangarSpace.removeVehicle (Runtime class dictionary)
- helpers.statistics.IHangarSpace - **DECLARES_PROPERTY** -> helpers.statistics.IHangarSpace.visibilityMask (Runtime property descriptor)
- helpers.statistics.IHangarSpace - **DECLARES_METHOD** -> helpers.statistics.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- helpers.statistics.IHangarSpace - **DECLARES_METHOD** -> helpers.statistics.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- helpers.statistics.IHangarSpace - **DECLARES_PROPERTY** -> helpers.statistics.IHangarSpace.space (Runtime property descriptor)
- helpers.statistics.IHangarSpace - **DECLARES_METHOD** -> helpers.statistics.IHangarSpace.init (Runtime class dictionary)
- helpers.statistics.IHangarSpace - **DECLARES_METHOD** -> helpers.statistics.IHangarSpace.refreshSpace (Runtime class dictionary)
- helpers.statistics.IHangarSpace - **DECLARES_METHOD** -> helpers.statistics.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- helpers.statistics.IHangarSpace - **DECLARES_METHOD** -> helpers.statistics.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- helpers.statistics.IHangarSpace - **DECLARES_METHOD** -> helpers.statistics.IHangarSpace.destroy (Runtime class dictionary)
- helpers.statistics.IHangarSpace - **DECLARES_METHOD** -> helpers.statistics.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- helpers.statistics.IHangarSpace - **DECLARES_PROPERTY** -> helpers.statistics.IHangarSpace.isPremium (Runtime property descriptor)
- helpers.statistics.IHangarSpace - **DECLARES_PROPERTY** -> helpers.statistics.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- helpers.statistics.IHangarSpace - **DECLARES_PROPERTY** -> helpers.statistics.IHangarSpace.spaceInited (Runtime property descriptor)
- helpers.statistics.IHangarSpace - **DECLARES_PROPERTY** -> helpers.statistics.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- helpers.statistics.IHangarSpace - **DECLARES_METHOD** -> helpers.statistics.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- helpers.statistics.IHangarSpace - **DECLARES_PROPERTY** -> helpers.statistics.IHangarSpace.spaceID (Runtime property descriptor)
- helpers.statistics.IHangarSpace - **DECLARES_PROPERTY** -> helpers.statistics.IHangarSpace.spacePath (Runtime property descriptor)
- helpers.statistics.IHangarSpace - **DECLARES_METHOD** -> helpers.statistics.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- helpers.statistics.IHangarSpace - **DECLARES_METHOD** -> helpers.statistics.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- helpers.statistics.IHangarSpace - **DECLARES_METHOD** -> helpers.statistics.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- helpers.statistics.IHangarSpace - **DECLARES_METHOD** -> helpers.statistics.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- helpers.statistics.IHangarSpace - **DECLARES_METHOD** -> helpers.statistics.IHangarSpace.spaceLoading (Runtime class dictionary)
- helpers.statistics.IHangarSpace - **DECLARES_PROPERTY** -> helpers.statistics.IHangarSpace.inited (Runtime property descriptor)
- helpers.statistics.IHangarSpace - **DECLARES_PROPERTY** -> helpers.statistics.IHangarSpace.videoCameraController (Runtime property descriptor)
- helpers.statistics.IHangarSpace - **DECLARES_METHOD** -> helpers.statistics.IHangarSpace.updateVehicle (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.statistics.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.statistics.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.statistics.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.statistics.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.statistics.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider - **DECLARES_PROPERTY** -> helpers.statistics.IBattleSessionProvider.dynamic (Runtime property descriptor)
- helpers.statistics.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.statistics.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.statistics.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider - **DECLARES_PROPERTY** -> helpers.statistics.IBattleSessionProvider.battleCache (Runtime property descriptor)
- helpers.statistics.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.statistics.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.statistics.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.statistics.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.statistics.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.statistics.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider - **DECLARES_PROPERTY** -> helpers.statistics.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- helpers.statistics.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.statistics.IBattleSessionProvider.start (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.statistics.IBattleSessionProvider.exit (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.statistics.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider - **DECLARES_PROPERTY** -> helpers.statistics.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- helpers.statistics.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.statistics.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.statistics.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.statistics.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.statistics.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.statistics.IBattleSessionProvider.stop (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.statistics.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.statistics.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider - **DECLARES_PROPERTY** -> helpers.statistics.IBattleSessionProvider.shared (Runtime property descriptor)
- helpers.statistics.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.statistics.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.statistics.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.statistics.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.statistics.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider - **DECLARES_PROPERTY** -> helpers.statistics.IBattleSessionProvider.invitations (Runtime property descriptor)
- helpers.statistics.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.statistics.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.statistics.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.statistics.IBattleSessionProvider.getCtx (Runtime class dictionary)
- helpers.statistics.IBattleSessionProvider - **DECLARES_METHOD** -> helpers.statistics.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- helpers.statistics.StatisticsCollector - **INHERITS** -> skeletons.helpers.statistics.IStatisticsCollector (Runtime class __bases__)
- helpers.statistics.StatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.StatisticsCollector.needCollectSystemData (Runtime class dictionary)
- helpers.statistics.StatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.StatisticsCollector._StatisticsCollector__updateIdle (Runtime class dictionary)
- helpers.statistics.StatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.StatisticsCollector._StatisticsCollector__getPresetIdx (Runtime class dictionary)
- helpers.statistics.StatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.StatisticsCollector.getStatistics (Runtime class dictionary)
- helpers.statistics.StatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.StatisticsCollector._StatisticsCollector__updatePrebattle (Runtime class dictionary)
- helpers.statistics.StatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.StatisticsCollector.stop (Runtime class dictionary)
- helpers.statistics.StatisticsCollector - **DECLARES_PROPERTY** -> helpers.statistics.StatisticsCollector.update (Runtime property descriptor)
- helpers.statistics.StatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.StatisticsCollector.getSessionData (Runtime class dictionary)
- helpers.statistics.StatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.StatisticsCollector.fini (Runtime class dictionary)
- helpers.statistics.StatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.StatisticsCollector.noteHangarLoadingState (Runtime class dictionary)
- helpers.statistics.StatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.StatisticsCollector.needCollectSessionData (Runtime class dictionary)
- helpers.statistics.StatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.StatisticsCollector._StatisticsCollector__onHangarSpaceLoaded (Runtime class dictionary)
- helpers.statistics.StatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.StatisticsCollector._StatisticsCollector__onSettingsChanged (Runtime class dictionary)
- helpers.statistics.StatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.StatisticsCollector._StatisticsCollector__onDRRChanged (Runtime class dictionary)
- helpers.statistics.StatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.StatisticsCollector._StatisticsCollector__updateBattle (Runtime class dictionary)
- helpers.statistics.StatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.StatisticsCollector.reset (Runtime class dictionary)
- helpers.statistics.StatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.StatisticsCollector.start (Runtime class dictionary)
- helpers.statistics.StatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.StatisticsCollector.init (Runtime class dictionary)
- helpers.statistics.StatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.StatisticsCollector.noteLastArenaData (Runtime class dictionary)
- helpers.statistics.StatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.StatisticsCollector._StatisticsCollector__onClientDisconnected (Runtime class dictionary)
- helpers.statistics.StatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.StatisticsCollector._StatisticsCollector__getSystemData (Runtime class dictionary)
- helpers.statistics.StatisticsCollector - **DECLARES_METHOD** -> helpers.statistics.StatisticsCollector._StatisticsCollector__getSessionData (Runtime class dictionary)
- helpers.statistics - **IMPORTS** -> BigWorld (Runtime module namespace reference)