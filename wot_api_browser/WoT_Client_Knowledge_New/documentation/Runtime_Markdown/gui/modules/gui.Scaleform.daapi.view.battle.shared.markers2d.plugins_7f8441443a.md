# gui.Scaleform.daapi.view.battle.shared.markers2d.plugins

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.markers2d.plugins
- **Objects:** 350
- **Updated:** 2026-12-02 11:00:49

## Objects

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/plugins.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 94, 
  "attribute_names": [
    "AUTOCOMMIT_COMMAND_NAMES", 
    "AreaMarker", 
    "AreaMarkerPlugin", 
    "AreaStaticMarkerPlugin", 
    "AvatarInputHandler", 
    "BINDING_ID", 
    "BaseAreaMarkerPlugin", 
    "BaseMarker", 
    "BattleReplay", 
    "BigWorld", 
    "COMMAND_NAME_TO_LOCATION_MARKER_SUBTYPE", 
    "CTRL_MODE_NAME", 
    "CallbackDataNames", 
    "ChatCommunicationComponent", 
    "CommonMarkerType", 
    "ControlModePlugin", 
    "DeathCamEvent", 
    "DefaultMarkerSubType", 
    "EquipmentsMarkerPlugin", 
    "EventBusPlugin", 
    "GRAPHICS", 
    "GameEvent", 
    "GuiColorsLoader", 
    "IArenaVehiclesController", 
    "IBattleSessionProvider", 
    "IMarkersManager", 
    "INGAME_GUI", 
    "INVALID_COMMAND_ID", 
    "INVALID_MARKER_ID", 
    "INVALID_MARKER_SUBTYPE", 
    "INVALID_TARGET_ID", 
    "IPlugin", 
    "ISettingsCore", 
    "LocationMarker", 
    "LocationMarkerSubType", 
    "MARKERS", 
    "MAX_DISTANCE_TEMP_STICKY", 
    "Marker", 
    "MarkerPlugin", 
    "MarkerType", 
    "Math", 
    "Matrix", 
    "RANDOM_BATTLE_BASE_ID", 
    "ReplyStateForMarker", 
    "SettingsPlugin", 
    "TeamsOrControlsPointsPlugin", 
    "VEHICLE_VIEW_STATE", 
    "VehicleMarkerSetting", 
    "VehicleMarkerTargetPlugin", 
    "VehicleMarkerTargetPluginReplayPlaying", 
    "VehicleMarkerTargetPluginReplayRecording", 
    "_ACTIONS", 
    "_AREA_STATIC_MARKER_DEFAULT_CREATED_TIME", 
    "_BASE_MARKER_BOUNDS", 
    "_BASE_MARKER_BOUND_MIN_SCALE", 
    "_BASE_MARKER_MIN_SCALE", 
    "_EQUIPMENT_DEFAULT_INTERVAL", 
    "_EQUIPMENT_DELAY_FORMAT", 
    "_EVENT_ID", 
    "_INNER_BASE_MARKER_BOUNDS", 
    "_INNER_STATIC_MARKER_BOUNDS", 
    "_LOCATION_SUBTYPE_TO_FLASH_SYMBOL_NAME", 
    "_STATIC_MARKER_BOUNDS", 
    "_STATIC_MARKER_BOUNDS_MIN_SCALE", 
    "_STATIC_MARKER_CULL_DISTANCE", 
    "_STATIC_MARKER_MIN_SCALE", 
    "_logger", 
    "absolute_import", 
    "aih_global_binding", 
    "avatar_getter", 
    "constants", 
    "defaultdict", 
    "dependency", 
    "findFirst", 
    "g_eventBus", 
    "g_locationPointManager", 
    "g_playerEvents", 
    "getUniqueTeamOrControlPointID", 
    "i18n", 
    "logging", 
    "makeCallbackWeak", 
    "markers", 
    "nextTick", 
    "partial", 
    "round_py2_style", 
    "settings", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getBCMarkerType", 
    "getTargetID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaMarker.getBCMarkerType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaMarker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaMarker.getTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaMarker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaMarkerPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_AreaStaticMarkerPlugin__checkMarkers", 
    "_AreaStaticMarkerPlugin__clazz", 
    "_AreaStaticMarkerPlugin__defaultPostfix", 
    "_AreaStaticMarkerPlugin__makeMarkerSticky", 
    "_AreaStaticMarkerPlugin__onArenaPeriodBattleState", 
    "_AreaStaticMarkerPlugin__onArenaPeriodChange", 
    "_AreaStaticMarkerPlugin__onStaticMarkerAdded", 
    "_AreaStaticMarkerPlugin__onStaticMarkerRemoved", 
    "_AreaStaticMarkerPlugin__onVehicleStateUpdated", 
    "_AreaStaticMarkerPlugin__prevPeriod", 
    "_AreaStaticMarkerPlugin__setInFocusForPlayer", 
    "_BOOST_START", 
    "_DISTANCE_FOR_MIN_Y_OFFSET", 
    "_MAX_Y_BOOST", 
    "_MAX_Y_OFFSET", 
    "_MIN_Y_OFFSET", 
    "_getMarkerFromTargetID", 
    "_markers", 
    "getMarkerSubtype", 
    "getMarkerType", 
    "getTargetIDFromMarkerID", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__checkMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__makeMarkerSticky

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, setSticky)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__onArenaPeriodBattleState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__onArenaPeriodChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, endTime, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__onStaticMarkerAdded

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__onStaticMarkerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__setInFocusForPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldTargetID, oldTargetType, newTargetID, newTargetType, oneShot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._getMarkerFromTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin.getMarkerSubtype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin.getMarkerType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin.getTargetIDFromMarkerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__adjustImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, impulseDir, impulseValue, camera, impulsePosition, vehicleSensitivity, impulseReason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__canReceiveServerGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__checkSections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__constructComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__identifyVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__isModeSwitchInPrebattlePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__onArenaStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__onVehicleMatrixBindingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isStatic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__setInitialControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__setupCtrls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._readCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.activatePostmortem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.ctrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.ctrlModeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.ctrls

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.deactivatePostmortem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.enableDynamicCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.enableHullLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.getAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.getAutorotation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.getDeathReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.getDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.getKillerVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.getMarkerPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.getTargeting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.handleAxisEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

**Additional Topics:** Events and Handlers, Controls and Input

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

**Additional Topics:** Events and Handlers, Controls and Input

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isATSPG

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isAllowToSwitchPositionOrFPV

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isCameraDynamic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isControlModeChangeAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isDetached

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isDualGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isFlashBangAllowed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isGuiVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isHullLockEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isMagneticAimEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isObserverFPV

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isSPG

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isSniperStabilized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isToControlModeSwitchEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isTwinGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.notifyCameraChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onControlModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onExplosionImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, impulseValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worldPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onObserverControlModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onProjectileHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, caliber, sensitivity, isOwnShot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onSpecificImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onVehicleCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, impactVelocity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onVehicleDeath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, exploded)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onVehicleShaken

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.reloadDynamicSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.remoteCameraSender

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.selectPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.setAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.setAutorotation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.setForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.setGUIVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.setKillerVehicleID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.setObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.showClientGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isShown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.showServerGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isShown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.switchAutorotation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.updateClientGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.updateDualAccGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.updateServerGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.updateShootingStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, canShoot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BINDING_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "AIM_OFFSET", 
    "CLIENT_GUN_MARKER_DATA_PROVIDER", 
    "CLIENT_GUN_MARKER_STATE", 
    "CLIENT_SPG_GUN_MARKER_DATA_PROVIDER", 
    "CTRL_MODE_NAME", 
    "DUAL_ACC_GUN_MARKER_DATA_PROVIDER", 
    "DUAL_ACC_GUN_MARKER_STATE", 
    "GUN_MARKERS_FLAGS", 
    "MULTI_GUN_COLLISIONS", 
    "RANGE", 
    "SERVER_GUN_MARKER_DATA_PROVIDER", 
    "SERVER_GUN_MARKER_STATE", 
    "SERVER_SPG_GUN_MARKER_DATA_PROVIDER", 
    "SPG_SHOTS_INDICATOR_STATE", 
    "STRATEGIC_CAMERA", 
    "ZOOM_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_BaseAreaMarkerPlugin__checkReplayFeedback", 
    "_BaseAreaMarkerPlugin__clazz", 
    "_BaseAreaMarkerPlugin__markers", 
    "_BaseAreaMarkerPlugin__onVehicleStateUpdated", 
    "_getMarkerFromTargetID", 
    "_onReplyFeedbackReceived", 
    "createMarker", 
    "deleteMarker", 
    "getMarkerSubtype", 
    "getMarkerType", 
    "getTargetIDFromMarkerID", 
    "invokeMarker", 
    "markerSetDistance", 
    "markers", 
    "setActiveState", 
    "setAllMarkersActive", 
    "setMarkerActive", 
    "setMarkerBoundEnabled", 
    "setMarkerLocationOffset", 
    "setMarkerMatrix", 
    "setMarkerObjectInFocus", 
    "setMarkerRenderInfo", 
    "setMarkerReplied", 
    "setMarkerSticky", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin._BaseAreaMarkerPlugin__checkReplayFeedback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin._BaseAreaMarkerPlugin__onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin._getMarkerFromTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin._onReplyFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, replierID, markerType, oldReplyCount, newReplyCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.createMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, targetID, symbol, matrixProvider, active, bcMarkerType, guiMarkerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.deleteMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.getMarkerSubtype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.getMarkerType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.getTargetIDFromMarkerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.invokeMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, methodName, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.markerSetDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, distance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.markers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setActiveState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setAllMarkersActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerBoundEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, isBoundEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerLocationOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, minYOffset, maxYOffset, distanceForMinYOffset, maxBoost, boostStart)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerObjectInFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, isBoundEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerRenderInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, minScale, offset, innerOffset, cullDistance, boundsMinScale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerReplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, isReplied)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerSticky

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, isSticky)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getActiveCommandID", 
    "getBoundCheckEnabled", 
    "getOwningTeam", 
    "setActiveCommandID", 
    "setBoundCheckEnabled", 
    "setOwningTeam"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker.getActiveCommandID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker.getBoundCheckEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker.getOwningTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker.setActiveCommandID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commandID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker.setBoundCheckEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker.setOwningTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, owningTeam)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.CTRL_MODE_NAME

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.CallbackDataNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APPLY_ZOOM", 
    "BW_CHAT2_REPLAY_ACTION_RECEIVED_CALLBACK", 
    "CLIENT_VEHICLE_STATE_GROUP", 
    "DYN_SQUAD_ACCEPT_ACTION_NAME", 
    "DYN_SQUAD_REJECT_ACTION_NAME", 
    "DYN_SQUAD_SEND_ACTION_NAME", 
    "GUN_DAMAGE_SOUND", 
    "HIDE_AUTO_AIM_MARKER", 
    "HIDE_BATTLE_HINT", 
    "HINT_CLOSE", 
    "HINT_COMPLETE", 
    "HINT_HIDE", 
    "HINT_ONHIDED", 
    "HINT_SHOW", 
    "MT_CONFIG_CALLBACK", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "SHOW_AUTO_AIM_MARKER", 
    "SHOW_BATTLE_HINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent._checkNextState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent._getMarkerFromTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent._onReplyFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, replierID, markerType, oldReplyCount, newReplyCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent._setActiveState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent._setMarkerReplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, isReplied)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent._setMarkerRepliesAndCheckState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent._setMarkerReplyCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, marker, replyCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ControlModePlugin__onAimOffsetChanged", 
    "_ControlModePlugin__onCameraChanged", 
    "_ControlModePlugin__onKillCamModeStateChanged", 
    "_ControlModePlugin__updatePivotForMarkers", 
    "_aimOffset", 
    "guiSessionProvider", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin._ControlModePlugin__onAimOffsetChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin._ControlModePlugin__onCameraChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin._ControlModePlugin__onKillCamModeStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin._ControlModePlugin__updatePivotForMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.DeathCamEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BEFORE_SIMULATION", 
    "DEATH_CAM_HIDDEN", 
    "DEATH_CAM_SPECTATOR_MODE", 
    "DEATH_CAM_STATE", 
    "EventType", 
    "SIMULATION_EXCL_FADES", 
    "SIMULATION_INCL_FADES", 
    "State"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.DeathCamEvent.EventType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.DeathCamEvent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.DeathCamEvent.State

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.DeathCamEvent"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "InvisibleFlags", 
    "_EventBusPlugin__handleGUIVisibility", 
    "_EventBusPlugin__handleMarkerVisibility", 
    "_EventBusPlugin__handlePbhActive", 
    "_EventBusPlugin__handlePbhInactive", 
    "_EventBusPlugin__handleShowExtendedInfo", 
    "_EventBusPlugin__setInvisibleFlag", 
    "_EventBusPlugin__state", 
    "_EventBusPlugin__updateVisibility", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin.InvisibleFlags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin._EventBusPlugin__handleGUIVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin._EventBusPlugin__handleMarkerVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin._EventBusPlugin__handlePbhActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin._EventBusPlugin__handlePbhInactive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin._EventBusPlugin__handleShowExtendedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin._EventBusPlugin__setInvisibleFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin._EventBusPlugin__updateVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GRAPHICS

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GRAPHICS.getColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GRAPHICS"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GRAPHICS.getCustomColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GRAPHICS"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GRAPHICS.getScreenConstants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GRAPHICS"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GameEvent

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_createCanvas", 
    "_setupPlugins", 
    "createMarker", 
    "destroyMarker", 
    "invokeMarker", 
    "setMarkerActive", 
    "setMarkerCullPlanarEnabled", 
    "setMarkerLocationOffset", 
    "setMarkerMatrix", 
    "setMarkerRenderInfo"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager._createCanvas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager._setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.createMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.destroyMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.invokeMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, *signature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.setMarkerActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.setMarkerCullPlanarEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.setMarkerLocationOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, minYOffset, maxYOffset, distanceForMinYOffset, maxBoost, boostStart)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.setMarkerMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.setMarkerRenderInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, minScale, bounds, innerBounds, cullDistance, markerBoundsScale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.chat_example

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.chat_shortcuts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.efficiencyribbons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.getRewardWindowBtnLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.getRewardWindowDescText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.getRewardWindowHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.getRewardWindowSubHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.siegeModeHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INVALID_COMMAND_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INVALID_MARKER_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INVALID_MARKER_SUBTYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_parentObj", 
    "fini", 
    "init", 
    "parentObj", 
    "reset", 
    "setAllMarkersActive", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.parentObj

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.setAllMarkersActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.LocationMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getMarkerSubtype", 
    "getPosition"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.LocationMarker.getMarkerSubtype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.LocationMarker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.LocationMarker.getPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.LocationMarker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MARKERS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ALLY", 
    "DEAD", 
    "ENEMY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._createMarkerWithMatrix

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._createMarkerWithPosition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._destroyMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._invokeMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, function, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerBoundEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, isBoundEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerLocationOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, minYOffset, maxYOffset, distanceForMinYOffset, maxBoost, boostStart)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerObjectInFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, isBoundEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerPlanarCullEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerRenderInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, minScale, offset, innerOffset, cullDistance, boundsMinScale)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerSticky

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, isSticky)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin.getMarkerSubtype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin.getMarkerType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin.getTargetIDFromMarkerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin.invokeMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerID, function, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin.setVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerType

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerType"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerType.getEnumValueByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (markerTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerType"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "applyPoint", 
    "applyToAxis", 
    "applyToOrigin", 
    "applyV4Point", 
    "applyVector", 
    "determinant", 
    "get", 
    "getElement", 
    "invert", 
    "invertOrthonormal", 
    "isMirrored", 
    "lookAt", 
    "orthogonalProjection", 
    "perspectiveProjection", 
    "pitch", 
    "postMultiply", 
    "preMultiply", 
    "roll", 
    "scale", 
    "set", 
    "setElement", 
    "setIdentity", 
    "setRotateX", 
    "setRotateY", 
    "setRotateYPR", 
    "setRotateZ", 
    "setScale", 
    "setTranslate", 
    "setZero", 
    "translation", 
    "yaw"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.applyPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.applyToAxis

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.applyToOrigin

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.applyV4Point

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.applyVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.determinant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.get

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

get(self: Math.Matrix, arg0: int, arg1: int) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.getElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.invert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.invertOrthonormal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.isMirrored

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.lookAt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.orthogonalProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.perspectiveProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.postMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.preMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.roll

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setIdentity

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setRotateX

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setRotateY

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setRotateYPR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setRotateZ

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setScale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setTranslate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.translation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ReplyStateForMarker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CREATE_STATE", 
    "NO_ACTION", 
    "REPLIED_ALLY_STATE", 
    "REPLIED_ME_STATE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ReplyStateForMarker._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ReplyStateForMarker"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VEHICLE_VIEW_STATE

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "OPTIONS", 
    "_VehicleMarkerSetting__getMarkerSettings", 
    "_get", 
    "_set", 
    "getDefaultValue", 
    "pack"
  ], 
  "bases": [
    "account_helpers.settings_core.options.StorageAccountSetting"
  ]
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPluginReplayPlaying

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin"
  ]
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPluginReplayRecording

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_handleAutoAimMarker"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin"
  ]
}

**Additional Topics:** Battle Interface and HUD, Replays and Battle Recording

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPluginReplayRecording._handleAutoAimMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPluginReplayRecording"
}

**Additional Topics:** Battle Interface and HUD, Replays and Battle Recording

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "BROADCAST_BATTLE_MESSAGE", 
    "BROADCAST_UNIT_MESSAGE", 
    "CUSTOM_ACTION_ID", 
    "DEINIT_BATTLE_CHAT", 
    "DEINIT_UNIT_CHAT", 
    "ENTER_VOIP_CHANNEL", 
    "FIND_USERS_BY_NAME", 
    "GET_VOIP_CREDENTIALS", 
    "INIT_BATTLE_CHAT", 
    "INIT_UNIT_CHAT", 
    "LEAVE_VOIP_CHANNEL", 
    "LOG_VIVOX_LOGIN", 
    "ON_BATTLE_MESSAGE_BROADCAST", 
    "ON_UNIT_MESSAGE_BROADCAST", 
    "REINIT_BATTLE_CHAT", 
    "RESPONSE_FAILURE", 
    "RESPONSE_SUCCESS", 
    "_ADMIN_COMMAND_START_ID", 
    "_BATTLE_ACTION_END_ID", 
    "_BATTLE_ACTION_START_ID", 
    "_BATTLE_CHAT_COMMAND_START_ID", 
    "_UNIT_ACTION_END_ID", 
    "_UNIT_ACTION_START_ID", 
    "_UNIT_COMMAND_START_ID", 
    "adminChatCommandFromActionID", 
    "battleChatCommandFromActionID", 
    "getActionName", 
    "isBattleChatAction", 
    "isChatActionSusceptibleToBan", 
    "isRateLimitedBroadcastFromClient", 
    "isUnitChatAction", 
    "unitChatCommandFromActionID"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.adminChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.battleChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.getActionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.isBattleChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.isChatActionSusceptibleToBan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.isRateLimitedBroadcastFromClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.isUnitChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.unitChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._AREA_STATIC_MARKER_DEFAULT_CREATED_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._BASE_MARKER_MIN_SCALE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._EQUIPMENT_DEFAULT_INTERVAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._EQUIPMENT_DELAY_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{0:.0f}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._EVENT_ID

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._STATIC_MARKER_CULL_DISTANCE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1800

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._STATIC_MARKER_MIN_SCALE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._logger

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.defaultdict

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.defaultdict"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.g_locationPointManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    {
      "name": "_LocationPointManager__activeLocationMarkerID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_LocationPointManager__markedAreas", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_CallbackDelayer__callbacks", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_LocationPointManager__visualisationData", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_LocationPointManager__resources", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "battleground.location_point_manager.LocationPointManager"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.getUniqueTeamOrControlPointID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (baseTeamID, baseID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.makeCallbackWeak

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.partial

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.round_py2_style

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._getMarkerFromTargetID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__onStaticMarkerRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__onArenaPeriodChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__checkMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__makeMarkerSticky (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin.getMarkerSubtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin.getTargetIDFromMarkerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__onStaticMarkerAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__onArenaPeriodBattleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin.getMarkerType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaStaticMarkerPlugin._AreaStaticMarkerPlugin__setInFocusForPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.preMultiply (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.perspectiveProjection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.set (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.applyVector (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setElement (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.applyToAxis (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.postMultiply (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.lookAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.invertOrthonormal (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.pitch (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.translation (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.yaw (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setRotateY (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setRotateX (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setTranslate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setRotateZ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.applyToOrigin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.orthogonalProjection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.scale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.applyV4Point (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.getElement (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setRotateYPR (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.roll (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.invert (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.determinant (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setZero (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.applyPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.isMirrored (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Matrix.setIdentity (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPluginReplayPlaying - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.LocationMarker - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.LocationMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.LocationMarker.getMarkerSubtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.LocationMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.LocationMarker.getPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker.setActiveCommandID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker.getActiveCommandID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker.getOwningTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker.setBoundCheckEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker.getBoundCheckEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseMarker.setOwningTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent - **INHERITS** -> gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent._setMarkerRepliesAndCheckState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent._getMarkerFromTargetID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent._setActiveState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent._setMarkerReplyCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent._setMarkerReplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent._onReplyFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent._checkNextState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaMarker - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaMarker.getBCMarkerType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaMarker.getTargetID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerType._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerType.getEnumValueByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins - **IMPORTS** -> AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.CallbackDataNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin - **INHERITS** -> gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._destroyMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._createMarkerWithMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin.getMarkerSubtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerObjectInFocus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin.getTargetIDFromMarkerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._createMarkerWithPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerLocationOffset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._invokeMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerBoundEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin.setVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin.invokeMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin.getMarkerType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerPlanarCullEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerSticky (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerRenderInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin._setMarkerActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.DeathCamEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.DeathCamEvent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.DeathCamEvent.EventType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.DeathCamEvent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.DeathCamEvent.State (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPluginReplayRecording - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPluginReplayRecording - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPluginReplayRecording._handleAutoAimMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.setAllMarkersActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.parentObj (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin._BaseAreaMarkerPlugin__checkReplayFeedback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerSticky (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin._BaseAreaMarkerPlugin__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin._getMarkerFromTargetID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.markerSetDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.deleteMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.getMarkerSubtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerBoundEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerObjectInFocus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.getTargetIDFromMarkerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setAllMarkersActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerLocationOffset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerRenderInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.invokeMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.markers (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.getMarkerType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.createMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setActiveState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin._onReplyFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin.setMarkerReplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.markers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BINDING_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.efficiencyribbons (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.getRewardWindowBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.chat_shortcuts (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.getRewardWindowHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.chat_example (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.getRewardWindowDescText (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.getRewardWindowSubHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.INGAME_GUI.siegeModeHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.setMarkerMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.setMarkerLocationOffset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager._createCanvas (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager._setupPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.setMarkerRenderInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.setMarkerCullPlanarEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.invokeMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.createMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.setMarkerActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager.destroyMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.defaultdict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.defaultdict.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GameEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin._ControlModePlugin__onKillCamModeStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin._ControlModePlugin__onCameraChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin._ControlModePlugin__updatePivotForMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ControlModePlugin._ControlModePlugin__onAimOffsetChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins - **EXPOSES_RUNTIME_INSTANCE** -> battleground.location_point_manager.LocationPointManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._EVENT_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **INHERITS** -> components_base.component_controller.ComponentController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.getMarkerPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.handleAxisEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.setKillerVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onVehicleDeath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isHullLockEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__setInitialControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.notifyCameraChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.selectPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.getAutorotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__setupCtrls (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.getDesiredShotPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isMagneticAimEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__canReceiveServerGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.showServerGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.enableDynamicCamera (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.activatePostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isControlModeChangeAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isAllowToSwitchPositionOrFPV (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.ctrls (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onSpecificImpulse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.getKillerVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.updateDualAccGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.updateClientGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__isModeSwitchInPrebattlePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.getTargeting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isCameraDynamic (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__checkSections (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onVehicleCollision (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isSniperStabilized (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.switchAutorotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onProjectileHit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.setAutorotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isTwinGun (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.handleKeyEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.ctrl (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.handleMouseEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.setAimingMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.updateServerGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.getAimingMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onVehicleShaken (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.enableHullLock (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.reloadDynamicSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isFlashBangAllowed (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isToControlModeSwitchEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__onVehicleMatrixBindingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isDetached (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.setForcedGuiControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__onRecreateDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.setGUIVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onControlModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._readCfg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.setObservedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.getDeathReason (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isSPG (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onObserverControlModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.updateShootingStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onExplosionImpulse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.remoteCameraSender (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isObserverFPV (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isGuiVisible (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__identifyVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.prerequisites (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__adjustImpulse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.onMinimapClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.showClientGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isATSPG (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__constructComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler._AvatarInputHandler__onArenaStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.ctrlModeName (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.deactivatePostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AvatarInputHandler.isDualGun (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MARKERS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GRAPHICS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GRAPHICS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GRAPHICS.getColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GRAPHICS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GRAPHICS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.GRAPHICS.getScreenConstants (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.unitChatCommandFromActionID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.adminChatCommandFromActionID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.getActionName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.battleChatCommandFromActionID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.isUnitChatAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.isChatActionSusceptibleToBan (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins._ACTIONS.isBattleChatAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin._EventBusPlugin__handleShowExtendedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin.InvisibleFlags (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin._EventBusPlugin__updateVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin._EventBusPlugin__handleMarkerVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin._EventBusPlugin__handlePbhActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin._EventBusPlugin__handleGUIVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin._EventBusPlugin__setInvisibleFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EventBusPlugin._EventBusPlugin__handlePbhInactive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaMarkerPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ReplyStateForMarker - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ReplyStateForMarker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ReplyStateForMarker._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting - **INHERITS** -> account_helpers.settings_core.options.StorageAccountSetting (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting._VehicleMarkerSetting__getMarkerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting.getDefaultValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting._set (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting._get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting.OPTIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerSetting.pack (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._VehicleMarkerTargetPlugin__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._onVehicleMarkerAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin.onVehicleMarkerRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._VehicleMarkerTargetPlugin__showExtendedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._hideAllMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._VehicleMarkerTargetPlugin__addAutoAimMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._destroyVehicleMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._handleAutoAimMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._VehicleMarkerTargetPlugin__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._addMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._hideVehicleMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin.onVehicleFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin._VehicleMarkerTargetPlugin__addMarkerToPool (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.VehicleMarkerTargetPlugin.onVehicleMarkerAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__onEquipmentMarkerShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin._getMarkerLinkage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__onEquipmentMarkerHide (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__clearCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__handleCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin._EquipmentsMarkerPlugin__setCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.DefaultMarkerSubType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.DefaultMarkerSubType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.DefaultMarkerSubType._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.CommonMarkerType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.CommonMarkerType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.CommonMarkerType._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin._SettingsPlugin__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin._SettingsPlugin__onScaleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin._setMarkerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.SettingsPlugin._SettingsPlugin__setColorsSchemes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.ChatCommunicationComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._getTerrainHeightAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__removeExistingMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._restart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__onRemoveCommandReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._getMarkerFromTargetID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__addControlPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__makeMarkerSticky (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin.getMarkerSubtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__onActionAddedToMarkerReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin.getTargetIDFromMarkerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__addActiveCommandsOnMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__addTeamBasePositions (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin.setAllMarkersActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__addBaseOrControlPointMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin.getMarkerType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__setInFocusForPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.TeamsOrControlsPointsPlugin._TeamsOrControlsPointsPlugin__onTeamChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins - **IMPORTS** -> gui.doc_loaders.GuiColorsLoader (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.getIsRepliedByPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.getIsSticky (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.setIsSticky (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.getIsReplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.setIsRepliedByPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.setIsReplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.setReplyCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.setState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.getReplyCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.getActiveCommandID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.getMarkerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.Marker.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.LocationMarkerSubType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.LocationMarkerSubType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.LocationMarkerSubType._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.plugins - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)