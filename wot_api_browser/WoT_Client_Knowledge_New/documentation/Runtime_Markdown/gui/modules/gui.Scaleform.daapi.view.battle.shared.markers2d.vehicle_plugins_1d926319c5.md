# gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins
- **Objects:** 269
- **Updated:** 2026-12-02 11:00:49

## Objects

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/vehicle_plugins.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "AvatarInputHandler", 
    "BATTLE_MARKER_STATES", 
    "BattleReplay", 
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "ChatCommunicationComponent", 
    "DefaultMarkerSubType", 
    "ENTITY_IN_FOCUS_TYPE", 
    "EntityInFocusData", 
    "GAME", 
    "IArenaVehiclesController", 
    "INVALID_MARKER_ID", 
    "INVALID_MARKER_SUBTYPE", 
    "MARKER_DEFAULT_HIT_STATES", 
    "MARKER_EMPTY_HIT_STATE", 
    "MARKER_FREQUENT_HIT_STATES", 
    "MARKER_HIT_EVENTS", 
    "MAX_DISTANCE_TEMP_STICKY", 
    "MarkerPlugin", 
    "MarkerState", 
    "MarkerTimer", 
    "MarkerType", 
    "Math", 
    "PLAYER_GUI_PROPS", 
    "PROTO_TYPE", 
    "R", 
    "RespawnableVehicleMarkerPlugin", 
    "TARGET_CHAT_CMD_FLAG", 
    "VEHICLE_VIEW_STATE", 
    "VehicleActions", 
    "VehicleMarkerPlugin", 
    "_DEFAULT_ACTIVE_COMMAND_TIME", 
    "_EVENT_ID", 
    "_HELP_ME_STATE", 
    "_INNER_VEHICLE_MARKER_BOUNDS", 
    "_STATUS_EFFECTS_PRIORITY", 
    "_VEHICLE_MARKER_BOUNDS", 
    "_VEHICLE_MARKER_BOUNDS_MIN_SCALE", 
    "_VEHICLE_MARKER_CULL_DISTANCE", 
    "_VEHICLE_MARKER_MIN_SCALE", 
    "absolute_import", 
    "almostEqual", 
    "avatar_getter", 
    "backport", 
    "constants", 
    "defaultdict", 
    "g_messengerEvents", 
    "g_playerEvents", 
    "isHunterBot", 
    "isSpawnedBot", 
    "markers", 
    "namedtuple", 
    "partial", 
    "proto_getter", 
    "settings", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 88, 
  "attribute_names": [
    "DEFAULT_AIH_WORLD_ID", 
    "_AvatarInputHandler__adjustImpulse", 
    "_AvatarInputHandler__aimOffset", 
    "_AvatarInputHandler__canReceiveServerGunMarker", 
    "_AvatarInputHandler__checkSections", 
    "_AvatarInputHandler__constructComponents", 
    "_AvatarInputHandler__ctrlModeName", 
    "_AvatarInputHandler__identifyVehicleType", 
    "_AvatarInputHandler__isModeSwitchInPrebattlePossible", 
    "_AvatarInputHandler__onArenaStarted", 
    "_AvatarInputHandler__onRecreateDevice", 
    "_AvatarInputHandler__onSettingsChanged", 
    "_AvatarInputHandler__onVehicleMatrixBindingChanged", 
    "_AvatarInputHandler__setInitialControlMode", 
    "_AvatarInputHandler__setupCtrls", 
    "_DYNAMIC_CAMERAS_ENABLED_KEY", 
    "_readCfg", 
    "activatePostmortem", 
    "appLoader", 
    "ctrl", 
    "ctrlModeName", 
    "ctrls", 
    "deactivatePostmortem", 
    "dualGunControl", 
    "enableDynamicCamera", 
    "enableHullLock", 
    "getAimingMode", 
    "getAutorotation", 
    "getDeathReason", 
    "getDesiredShotPoint", 
    "getKillerVehicleID", 
    "getMarkerPoint", 
    "getTargeting", 
    "handleAxisEvent", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isATSPG", 
    "isAllowToSwitchPositionOrFPV", 
    "isCameraDynamic", 
    "isControlModeChangeAllowed", 
    "isDetached", 
    "isDualGun", 
    "isFlashBangAllowed", 
    "isGuiVisible", 
    "isHullLockEnabled", 
    "isMagneticAimEnabled", 
    "isObserverFPV", 
    "isSPG", 
    "isSniperStabilized", 
    "isStarted", 
    "isToControlModeSwitchEnabled", 
    "isTwinGun", 
    "movingToRespawnBase", 
    "notifyCameraChanged", 
    "onControlModeChanged", 
    "onExplosionImpulse", 
    "onMinimapClicked", 
    "onObserverControlModeChanged", 
    "onProjectileHit", 
    "onSpecificImpulse", 
    "onVehicleCollision", 
    "onVehicleDeath", 
    "onVehicleShaken", 
    "prerequisites", 
    "reloadDynamicSettings", 
    "remoteCameraSender", 
    "selectPlayer", 
    "setAimingMode", 
    "setAutorotation", 
    "setForcedGuiControlMode", 
    "setGUIVisible", 
    "setKillerVehicleID", 
    "setObservedVehicle", 
    "settingsCore", 
    "showClientGunMarkers", 
    "showServerGunMarker", 
    "siegeModeControl", 
    "siegeModeNotifier", 
    "start", 
    "stop", 
    "switchAutorotation", 
    "updateClientGunMarker", 
    "updateDualAccGunMarker", 
    "updateServerGunMarker", 
    "updateShootingStatus"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer", 
    "components_base.component_controller.ComponentController"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__adjustImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, impulseDir, impulseValue, camera, impulsePosition, vehicleSensitivity, impulseReason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__canReceiveServerGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__checkSections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__constructComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__identifyVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__isModeSwitchInPrebattlePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__onArenaStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__onVehicleMatrixBindingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isStatic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__setInitialControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__setupCtrls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._readCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.activatePostmortem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.ctrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.ctrlModeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.ctrls

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.deactivatePostmortem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.enableDynamicCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.enableHullLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.getAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.getAutorotation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.getDeathReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.getDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.getKillerVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.getMarkerPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.getTargeting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.handleAxisEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

**Additional Topics:** Events and Handlers, Controls and Input

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

**Additional Topics:** Events and Handlers, Controls and Input

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isATSPG

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isAllowToSwitchPositionOrFPV

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isCameraDynamic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isControlModeChangeAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isDetached

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isDualGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isFlashBangAllowed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isGuiVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isHullLockEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isMagneticAimEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isObserverFPV

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isSPG

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isSniperStabilized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isToControlModeSwitchEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isTwinGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.notifyCameraChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onControlModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onExplosionImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, impulseValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worldPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onObserverControlModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onProjectileHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, caliber, sensitivity, isOwnShot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onSpecificImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onVehicleCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, impactVelocity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onVehicleDeath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, exploded)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onVehicleShaken

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.reloadDynamicSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.remoteCameraSender

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.selectPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.setAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.setAutorotation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.setForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.setGUIVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.setKillerVehicleID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.setObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.showClientGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isShown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.showServerGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isShown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.switchAutorotation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.updateClientGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.updateDualAccGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.updateServerGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.updateShootingStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, canShoot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.BATTLE_MARKER_STATES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE_STATE", 
    "BERSERKER_STATE", 
    "COMP7_AGGRESSIVE_DETECTION_STATE", 
    "COMP7_ALLY_SUPPORT_STATE", 
    "COMP7_AOE_HEAL_STATE", 
    "COMP7_AOE_INSPIRE_STATE", 
    "COMP7_ARTYLLERY_SUPPORT_STATE", 
    "COMP7_BERSERK_STATE", 
    "COMP7_CONCENTRATION_STATE", 
    "COMP7_FAST_RECHARGE_STATE", 
    "COMP7_HUNTER_STATE", 
    "COMP7_ILLUMINATION_FLARE_MARKER", 
    "COMP7_JUGGERNAUT_STATE", 
    "COMP7_MARCH_STATE", 
    "COMP7_POINT_RECON_STATE", 
    "COMP7_RISKY_ATTACK_HEAL_STATE", 
    "COMP7_RISKY_ATTACK_STATE", 
    "COMP7_SNIPER_STATE", 
    "COMP7_SURE_SHOT_STATE", 
    "CONFIRMED_STATE", 
    "DEBUFF_STATE", 
    "ENGINEER_STATE", 
    "FIRE_CIRCLE_STATE", 
    "FL_REGENERATION_KIT_STATE", 
    "HEALING_STATE", 
    "INSPIRED_STATE", 
    "INSPIRING_STATE", 
    "REPAIRING_STATE", 
    "SHOT_PASSION_STATE", 
    "STEALTH_STATE", 
    "STUN_STATE", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "THUNDER_STRIKE_STATE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.CTRL_MODE_NAME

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_checkNextState", 
    "_getMarkerFromTargetID", 
    "_onReplyFeedbackReceived", 
    "_setActiveState", 
    "_setMarkerReplied", 
    "_setMarkerRepliesAndCheckState", 
    "_setMarkerReplyCount", 
    "sessionProvider", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.shared.utils.plugins.IPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent._checkNextState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent._getMarkerFromTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent._onReplyFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, replierID, markerType, oldReplyCount, newReplyCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent._setActiveState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent._setMarkerReplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, isReplied)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent._setMarkerRepliesAndCheckState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent._setMarkerReplyCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, replyCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.DefaultMarkerSubType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALLY_MARKER_SUBTYPE", 
    "ENEMY_MARKER_SUBTYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.DefaultMarkerSubType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.DefaultMarkerSubType"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ENTITY_IN_FOCUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "DESTRUCTIBLE_ENTITY", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

EntityInFocusData(isInFocus, entityTypeInFocus)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "entityTypeInFocus", 
    "isInFocus"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new EntityInFocusData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new EntityInFocusData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData.entityTypeInFocus

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData.isInFocus

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.GAME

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController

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

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic, Vehicles

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.invalidatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.invalidateVehicleStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.invalidateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.updatePriorityChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, chatCommand, durationMS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.updateTriggeredChatCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatCommands, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.updateVehiclesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.INVALID_MARKER_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.INVALID_MARKER_SUBTYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MAX_DISTANCE_TEMP_STICKY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

350

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_createMarkerWithMatrix", 
    "_createMarkerWithPosition", 
    "_destroyMarker", 
    "_invokeMarker", 
    "_setMarkerActive", 
    "_setMarkerBoundEnabled", 
    "_setMarkerLocationOffset", 
    "_setMarkerMatrix", 
    "_setMarkerObjectInFocus", 
    "_setMarkerPlanarCullEnabled", 
    "_setMarkerPosition", 
    "_setMarkerRenderInfo", 
    "_setMarkerSticky", 
    "getMarkerSubtype", 
    "getMarkerType", 
    "getTargetIDFromMarkerID", 
    "invokeMarker", 
    "sessionProvider", 
    "setVisibility", 
    "settingsCore"
  ], 
  "bases": [
    "gui.shared.utils.plugins.IPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._createMarkerWithMatrix

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._createMarkerWithPosition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._destroyMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._invokeMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, function, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerBoundEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, isBoundEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerLocationOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, minYOffset, maxYOffset, distanceForMinYOffset, maxBoost, boostStart)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerObjectInFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, isBoundEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerPlanarCullEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerRenderInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, minScale, offset, innerOffset, cullDistance, boundsMinScale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerSticky

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, isSticky)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin.getMarkerSubtype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin.getMarkerType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin.getTargetIDFromMarkerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin.invokeMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, function, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin.setVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

MarkerState(statusID, isSourceVehicle)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSourceVehicle", 
    "statusID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MarkerState object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MarkerState object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState.isSourceVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState.statusID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_MarkerTimer__animated", 
    "_MarkerTimer__isSourceVehicle", 
    "_MarkerTimer__showCountdown", 
    "_MarkerTimer__statusID", 
    "_MarkerTimer__vehicleID", 
    "_hideView", 
    "_setViewSnapshot", 
    "_showView", 
    "getStatusID", 
    "remove"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer._hideView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer._setViewSnapshot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer._showView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer.getStatusID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerType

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerType"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerType.getEnumValueByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (markerTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerType"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.PROTO_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.R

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_restoreMarker", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
  ]
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin._restoreMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, vProxy, vInfo, guiProps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.TARGET_CHAT_CMD_FLAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VEHICLE_VIEW_STATE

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_VehicleActions__ACTIONS", 
    "getBitMask", 
    "isHunting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleActions.getBitMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleActions"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleActions.isHunting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleActions"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 107, 
  "attribute_names": [
    "_VehicleMarkerPlugin__addMarkerToPool", 
    "_VehicleMarkerPlugin__callbackIDs", 
    "_VehicleMarkerPlugin__canUpdateStatus", 
    "_VehicleMarkerPlugin__checkInspireMarker", 
    "_VehicleMarkerPlugin__followingIgnoredTank", 
    "_VehicleMarkerPlugin__getVehicleMarkerPositionByVehicleID", 
    "_VehicleMarkerPlugin__handleCallback", 
    "_VehicleMarkerPlugin__hide", 
    "_VehicleMarkerPlugin__invalidateCurrentVehicle", 
    "_VehicleMarkerPlugin__isFPVVehicle", 
    "_VehicleMarkerPlugin__isStatusActive", 
    "_VehicleMarkerPlugin__isVehicleFocusAllowed", 
    "_VehicleMarkerPlugin__makeMarkerSticky", 
    "_VehicleMarkerPlugin__markerHitStates", 
    "_VehicleMarkerPlugin__onCameraChanged", 
    "_VehicleMarkerPlugin__onEquipmentComponentUpdated", 
    "_VehicleMarkerPlugin__onPlayerSpeaking", 
    "_VehicleMarkerPlugin__onRemoveCommandReceived", 
    "_VehicleMarkerPlugin__onSettingsChanged", 
    "_VehicleMarkerPlugin__onTeamChanged", 
    "_VehicleMarkerPlugin__onVehicleInFocus", 
    "_VehicleMarkerPlugin__onVehicleMarkerAdded", 
    "_VehicleMarkerPlugin__onVehicleMarkerRemoved", 
    "_VehicleMarkerPlugin__onVehicleModelChanged", 
    "_VehicleMarkerPlugin__removeMarkerCallback", 
    "_VehicleMarkerPlugin__removeMarkerCallbacks", 
    "_VehicleMarkerPlugin__setEntityName", 
    "_VehicleMarkerPlugin__setInFocusForPlayer", 
    "_VehicleMarkerPlugin__setupDynamic", 
    "_VehicleMarkerPlugin__showActionMarker", 
    "_VehicleMarkerPlugin__showDamageIcon", 
    "_VehicleMarkerPlugin__statusCompareFunction", 
    "_VehicleMarkerPlugin__stopActionMarker", 
    "_VehicleMarkerPlugin__targetedMarkerFromCppID", 
    "_VehicleMarkerPlugin__targetedTankMarkerID", 
    "_VehicleMarkerPlugin__updateDebuffMarker", 
    "_VehicleMarkerPlugin__updateFLRegenerationKitMarker", 
    "_VehicleMarkerPlugin__updateHealingMarker", 
    "_VehicleMarkerPlugin__updatePassiveEngineeringMarker", 
    "_VehicleMarkerPlugin__updateStealthRadarMarker", 
    "_addMarkerTimer", 
    "_clazz", 
    "_destroyVehicleMarker", 
    "_getActiveCommandTime", 
    "_getCullDistanceForVehicle", 
    "_getGuiPropsName", 
    "_getHitState", 
    "_getHitStateVO", 
    "_getImprovedRammingAnimationDamage", 
    "_getMarker2dType", 
    "_getMarkerFromTargetID", 
    "_getMarkerStatusPriority", 
    "_getMarkerSymbol", 
    "_getVehicleClassTag", 
    "_getVehicleDamageType", 
    "_getVehicleLevel", 
    "_getVehicleName", 
    "_hideVehicleMarker", 
    "_isSquadIndicatorEnabled", 
    "_markerTimers", 
    "_markers", 
    "_markersStates", 
    "_needsMarker", 
    "_onChatCommandTargetUpdate", 
    "_onReplyFeedbackReceived", 
    "_onSightPointerSpotted", 
    "_onVehicleFeedbackReceived", 
    "_onVehicleStateUpdated", 
    "_playerVehicleID", 
    "_removeMarkerTimer", 
    "_restoreMarker", 
    "_setHealthMarker", 
    "_setMarkerInitialState", 
    "_setMarkerRenderInfoWithArguments", 
    "_setVehicleInfo", 
    "_setVehicleInfoMarker", 
    "_setupHealth", 
    "_updateHealthMarker", 
    "_updateInspireMarker", 
    "_updateMarkerState", 
    "_updateMarkerTimer", 
    "_updateRepairingMarker", 
    "_updateStatusEffectTimer", 
    "_updateStatusMarkerState", 
    "_updateStunMarker", 
    "_updateVehicleHealth", 
    "addVehicleInfo", 
    "bwProto", 
    "getMarkerSubtype", 
    "getMarkerType", 
    "getTargetIDFromMarkerID", 
    "getVehicleMarker", 
    "getVehicleMarkerID", 
    "hideMarkerTimer", 
    "invalidateArenaInfo", 
    "invalidatePlayerStatus", 
    "invalidateVehiclesInfo", 
    "showMarkerTimer", 
    "start", 
    "stop", 
    "updateMarkerTimer", 
    "updateTargetDesignatorSpottedMarkerTimer", 
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__addMarkerToPool

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__canUpdateStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__checkInspireMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__getVehicleMarkerPositionByVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD, Vehicles

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__handleCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handle, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__invalidateCurrentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__isFPVVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__isStatusActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (statusID, activeStatuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__isVehicleFocusAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focusedMarker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__makeMarkerSticky

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, setSticky, isOneShot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onCameraChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onEquipmentComponentUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, vehicleID, equipmentInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onPlayerSpeaking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onRemoveCommandReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onTeamChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleInFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, entityInFocusData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD, Vehicles

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleMarkerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vProxy, vInfo, guiProps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleMarkerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleModelChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, matrixProvider)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__removeMarkerCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__removeMarkerCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__setEntityName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__setInFocusForPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldTargetID, oldTargetType, newTargetID, newTargetType, isOneShot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__setupDynamic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__showActionMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handle, newAction, vehicleID, numberOfReplies, isTargetForPlayer, isPermanent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__statusCompareFunction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__stopActionMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateDebuffMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateFLRegenerationKitMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateHealingMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updatePassiveEngineeringMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateStealthRadarMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._addMarkerTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._destroyVehicleMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getActiveCommandTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getCullDistanceForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getGuiPropsName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo, guiProps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getHitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getHitStateVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getImprovedRammingAnimationDamage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getMarker2dType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getMarkerFromTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getMarkerStatusPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getMarkerSymbol

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getVehicleClassTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getVehicleDamageType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerInfo, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getVehicleName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nameParts, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._hideVehicleMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._needsMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._onChatCommandTargetUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, chatCommandStates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._onReplyFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, replierID, markerType, oldReplyCount, newReplyCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._onSightPointerSpotted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._onVehicleFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, vehicleID, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._removeMarkerTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._restoreMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, vProxy, vInfo, guiProps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._setHealthMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, newHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._setMarkerInitialState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, vInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._setMarkerRenderInfoWithArguments

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._setVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, vInfo, guiProps, nameParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD, Vehicles

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._setVehicleInfoMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD, Vehicles

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._setupHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateHealthMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, newHealth, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateInspireMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateMarkerState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateMarkerTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateRepairingMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateStatusEffectTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handle, statusID, leftTime, animated)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateStatusMarkerState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateStunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, newHealth, aInfo, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD, Vehicles

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.getMarkerSubtype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.getMarkerType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.getTargetIDFromMarkerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.getVehicleMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.getVehicleMarkerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.hideMarkerTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.invalidateArenaInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Logic, Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.invalidatePlayerStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, vInfoVO, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.invalidateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.showMarkerTimer

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.updateMarkerTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handle, leftTime, animated, statusID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.updateTargetDesignatorSpottedMarkerTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, handle, ctrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.updateVehiclesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updated, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins._DEFAULT_ACTIVE_COMMAND_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins._EVENT_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 88, 
  "attribute_names": [
    "DAMAGE_LOG_SUMMARY", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "ENEMY_DAMAGED_DEVICE_PLAYER", 
    "ENEMY_DAMAGED_HP_PLAYER", 
    "ENEMY_SECTOR_CAPTURED", 
    "ENTITY_IN_FOCUS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_VEHICLE_DAMAGES_DEVICES", 
    "ILLUMINATION_FLARE_SPOTTED_MARKER", 
    "INSPIRE_ASSIST", 
    "LS_GAMEPLAY_ACTION", 
    "LS_NO_HIT", 
    "MINIMAP_MARK_BASE", 
    "MINIMAP_MARK_CELL", 
    "MINIMAP_MARK_OBJECTIVE", 
    "MINIMAP_MARK_POSITION", 
    "MINIMAP_SHOW_MARKER", 
    "PLAYER_ASSIST_TO_KILL_ENEMY", 
    "PLAYER_ASSIST_TO_STUN_ENEMY", 
    "PLAYER_BLOCKED_CAPTURE", 
    "PLAYER_CAPTURED_BASE", 
    "PLAYER_DAMAGED_DEVICE_ENEMY", 
    "PLAYER_DAMAGED_HP_ENEMY", 
    "PLAYER_DROPPED_CAPTURE", 
    "PLAYER_KILLED_ENEMY", 
    "PLAYER_SPOTTED_ENEMY", 
    "PLAYER_STUN_ENEMIES", 
    "PLAYER_USED_ARMOR", 
    "POSTMORTEM_SUMMARY", 
    "SHOW_VEHICLE_DAMAGES_DEVICES", 
    "SMOKE_ASSIST", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "VEHICLE_ACTIVE_GUN_CHANGED", 
    "VEHICLE_AGGRESSIVE_DETECTION", 
    "VEHICLE_ALLY_SUPPORT", 
    "VEHICLE_AOE_HEAL", 
    "VEHICLE_AOE_INSPIRE", 
    "VEHICLE_ARMOR_MISSED", 
    "VEHICLE_ARMOR_PIERCED", 
    "VEHICLE_ARMOR_SCREEN_BLOCKED", 
    "VEHICLE_ATTRS_CHANGED", 
    "VEHICLE_BERSERK", 
    "VEHICLE_CONCENTRATION", 
    "VEHICLE_CRITICAL_HIT", 
    "VEHICLE_CRITICAL_HIT_CHASSIS", 
    "VEHICLE_CRITICAL_HIT_CHASSIS_PIERCED", 
    "VEHICLE_CUSTOM_MARKER", 
    "VEHICLE_DEAD", 
    "VEHICLE_DEBUFF", 
    "VEHICLE_DETECTED", 
    "VEHICLE_FAST_RECHARGE", 
    "VEHICLE_FRONTLINE_REGENERATION_KIT_ACTIVE", 
    "VEHICLE_FRONTLINE_STEALTH_RADAR_ACTIVE", 
    "VEHICLE_HAS_AMMO", 
    "VEHICLE_HEALTH", 
    "VEHICLE_HEALTH_ADDED", 
    "VEHICLE_HEAL_POINT", 
    "VEHICLE_HIT", 
    "VEHICLE_HUNTER", 
    "VEHICLE_INSPIRE", 
    "VEHICLE_JUGGERNAUT", 
    "VEHICLE_MARCH", 
    "VEHICLE_PASSIVE_ENGINEERING", 
    "VEHICLE_POINT_RECON", 
    "VEHICLE_RECOVERY_CANCELED", 
    "VEHICLE_RECOVERY_KEY_PRESSED", 
    "VEHICLE_RECOVERY_STATE_UPDATE", 
    "VEHICLE_RED_LINE", 
    "VEHICLE_REPAIR_POINT", 
    "VEHICLE_RICOCHET", 
    "VEHICLE_RISKY_ATTACK_BUFF", 
    "VEHICLE_RISKY_ATTACK_HEAL", 
    "VEHICLE_SHOW_MARKER", 
    "VEHICLE_SHOW_MESSAGE", 
    "VEHICLE_SIGHT_POINTER_SPOTTED", 
    "VEHICLE_SNIPER", 
    "VEHICLE_STUN", 
    "VEHICLE_SURE_SHOT", 
    "VEHICLE_TRACK_BLOCKED", 
    "VEHICLE_VISIBILITY_CHANGED", 
    "VEHICLE_WHEEL_BLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins._HELP_ME_STATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

help_me

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins._VEHICLE_MARKER_CULL_DISTANCE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins._VEHICLE_MARKER_MIN_SCALE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.almostEqual

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.defaultdict"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.isHunterBot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleTags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.isSpawnedBot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleTags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.proto_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.proto_getter"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.timers_common.PythonTimer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer._hideView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer.getStatusID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer._setViewSnapshot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerTimer._showView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin._restoreMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.DefaultMarkerSubType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.DefaultMarkerSubType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.DefaultMarkerSubType._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.GAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerType._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerType.getEnumValueByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState.isSourceVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState.statusID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerState._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.defaultdict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.defaultdict.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__setupDynamic (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__statusCompareFunction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._setupHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getMarkerFromTargetID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__isVehicleFocusAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._setMarkerRenderInfoWithArguments (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onEquipmentComponentUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._setHealthMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onTeamChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__invalidateCurrentVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getVehicleClassTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getVehicleName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__getVehicleMarkerPositionByVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateInspireMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateStatusEffectTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getHitState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._hideVehicleMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.invalidateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__setEntityName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleInFocus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getMarkerStatusPriority (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.updateTargetDesignatorSpottedMarkerTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleMarkerRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._addMarkerTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._onChatCommandTargetUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateRepairingMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__isFPVVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getMarker2dType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._needsMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._setVehicleInfoMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.getTargetIDFromMarkerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateMarkerState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__removeMarkerCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._setMarkerInitialState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleModelChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._removeMarkerTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getActiveCommandTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onCameraChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__isStatusActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__showActionMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.getVehicleMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._onReplyFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__removeMarkerCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateFLRegenerationKitMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateHealthMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.invalidatePlayerStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__canUpdateStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateMarkerTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getGuiPropsName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.invalidateArenaInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__handleCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._onVehicleFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.showMarkerTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.hideMarkerTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getHitStateVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateStealthRadarMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.getMarkerType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateStatusMarkerState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.updateMarkerTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onRemoveCommandReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._onSightPointerSpotted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._setVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._destroyVehicleMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getVehicleDamageType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getImprovedRammingAnimationDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__checkInspireMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updatePassiveEngineeringMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__stopActionMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getCullDistanceForVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onVehicleMarkerAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateDebuffMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__onPlayerSpeaking (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._getMarkerSymbol (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__addMarkerToPool (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__updateHealingMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.getVehicleMarkerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.updateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._restoreMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin.getMarkerSubtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__setInFocusForPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._updateStunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleMarkerPlugin._VehicleMarkerPlugin__makeMarkerSticky (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin - **INHERITS** -> gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._destroyMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._createMarkerWithMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin.getMarkerSubtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerObjectInFocus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin.getTargetIDFromMarkerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._createMarkerWithPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerLocationOffset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._invokeMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerBoundEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin.setVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin.invokeMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin.getMarkerType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerPlanarCullEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerSticky (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerRenderInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.MarkerPlugin._setMarkerActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins._EVENT_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleActions - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleActions - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleActions.isHunting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleActions - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.VehicleActions.getBitMask (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ENTITY_IN_FOCUS_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **INHERITS** -> components_base.component_controller.ComponentController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.getMarkerPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.handleAxisEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.setKillerVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onVehicleDeath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isHullLockEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__setInitialControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.notifyCameraChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.selectPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.getAutorotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__setupCtrls (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.getDesiredShotPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isMagneticAimEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__canReceiveServerGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.showServerGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.enableDynamicCamera (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.activatePostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isControlModeChangeAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isAllowToSwitchPositionOrFPV (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.ctrls (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onSpecificImpulse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.getKillerVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.updateDualAccGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.updateClientGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__isModeSwitchInPrebattlePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.getTargeting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isCameraDynamic (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__checkSections (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onVehicleCollision (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isSniperStabilized (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.switchAutorotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onProjectileHit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.setAutorotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isTwinGun (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.handleKeyEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.ctrl (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.handleMouseEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.setAimingMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.updateServerGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.getAimingMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onVehicleShaken (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.enableHullLock (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.reloadDynamicSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isFlashBangAllowed (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isToControlModeSwitchEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__onVehicleMatrixBindingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isDetached (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.setForcedGuiControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__onRecreateDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.setGUIVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onControlModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._readCfg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.setObservedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.getDeathReason (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isSPG (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onObserverControlModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.updateShootingStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onExplosionImpulse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.remoteCameraSender (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isObserverFPV (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isGuiVisible (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__identifyVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.prerequisites (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__adjustImpulse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.onMinimapClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.showClientGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isATSPG (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__constructComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler._AvatarInputHandler__onArenaStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.ctrlModeName (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.deactivatePostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.AvatarInputHandler.isDualGun (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData.entityTypeInFocus (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData.isInFocus (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.EntityInFocusData._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent - **INHERITS** -> gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent._setMarkerRepliesAndCheckState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent._getMarkerFromTargetID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent._setActiveState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent._setMarkerReplyCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent._setMarkerReplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent._onReplyFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.ChatCommunicationComponent._checkNextState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.BATTLE_MARKER_STATES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.proto_getter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.proto_getter.get (Runtime class dictionary)