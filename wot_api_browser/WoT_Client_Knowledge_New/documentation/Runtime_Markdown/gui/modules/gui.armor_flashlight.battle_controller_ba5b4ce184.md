# gui.armor_flashlight.battle_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.armor_flashlight.battle_controller
- **Objects:** 350
- **Updated:** 2026-12-02 11:03:51

## Objects

### gui.armor_flashlight.battle_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/armor_flashlight/battle_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_CAPS", 
    "ArmorFlashlight", 
    "ArmorFlashlightBattleController", 
    "ArmorFlashlightHideReason", 
    "AvatarInputHandler", 
    "BATTLE_CTRL_ID", 
    "BINDING_ID", 
    "BigWorld", 
    "BitmaskHelper", 
    "CGF", 
    "CROSSHAIR_VIEW_ID", 
    "CTRL_MODE_NAME", 
    "GRAPHICS", 
    "GUN_MARKER_FLAG", 
    "GUN_MARKER_TYPE", 
    "GUN_PIERCING", 
    "IArenaLoadController", 
    "IArmorFlashlightBattleController", 
    "IBattleSessionProvider", 
    "ISettingsCore", 
    "POST_PROCESSING_QUALITY", 
    "SETTINGS_TRIGGER_CHANGES", 
    "SHELL_TYPES_INDICES", 
    "VALID_CTRL_MODES", 
    "Vector3", 
    "Vehicle", 
    "_collisionIsBad", 
    "_inputIsBad", 
    "_logger", 
    "aih_global_binding", 
    "armor_flashlight", 
    "avatar_getter", 
    "computePiercingPowerAtDist", 
    "dependency", 
    "getAllMatInfos", 
    "getConfig", 
    "getShellImpactParams", 
    "isFeatureEnabled", 
    "isPlayerAvatar", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ArmorFlashlight

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "COLOR_SCHEMA", 
    "ENABLED", 
    "FILL", 
    "OPACITY", 
    "RESOLUTION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_ArmorFlashlightBattleController__updateArmorFlashlightSingletonVisibility", 
    "_hide", 
    "_onArenaVehicleKilled", 
    "_onCrosshairViewChanged", 
    "_onSettingsChanged", 
    "_resolveTargetTank", 
    "_setSettings", 
    "_setShootingParams", 
    "_startFlashlight", 
    "_stopFlashlight", 
    "_subscribeToBattleSessionEvents", 
    "_unsubscribeFromBattleSessionEvents", 
    "_updateVisibilityState", 
    "addHideReason", 
    "clientMarkerDataProvider", 
    "getControllerID", 
    "gunMarkersFlags", 
    "removeHideReason", 
    "serverMarkerDataProvider", 
    "sessionProvider", 
    "settingsCore", 
    "spaceLoadCompleted", 
    "stopControl", 
    "toggle", 
    "zoomFactor"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.armor_flashlight.interfaces.IArmorFlashlightBattleController"
  ]
}

**Additional Topics:** Battle Logic, Armor and Protection, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._ArmorFlashlightBattleController__updateArmorFlashlightSingletonVisibility

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController"
}

**Additional Topics:** Battle Logic, Armor and Protection, Detection and Visibility, Entities and Components

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController"
}

**Additional Topics:** Battle Logic, Armor and Protection, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._onArenaVehicleKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController"
}

**Additional Topics:** Battle Logic

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._onCrosshairViewChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController"
}

**Additional Topics:** Battle Logic

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController"
}

**Additional Topics:** Battle Logic, Armor and Protection, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._resolveTargetTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appearing)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController"
}

**Additional Topics:** Battle Logic, Armor and Protection, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController"
}

**Additional Topics:** Battle Logic, Armor and Protection, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._setShootingParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitPoint, direction, gunAimingCircleSize)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController"
}

**Additional Topics:** Battle Logic, Armor and Protection, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._startFlashlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController"
}

**Additional Topics:** Battle Logic, Armor and Protection, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._stopFlashlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController"
}

**Additional Topics:** Battle Logic, Armor and Protection, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._subscribeToBattleSessionEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController"
}

**Additional Topics:** Battle Logic, Events and Handlers, Armor and Protection, Entities and Components

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._unsubscribeFromBattleSessionEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController"
}

**Additional Topics:** Battle Logic, Events and Handlers, Armor and Protection, Entities and Components

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._updateVisibilityState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, markerType, gunMarkerState, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController"
}

**Additional Topics:** Battle Logic, Armor and Protection, Detection and Visibility, Entities and Components

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController.addHideReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController"
}

**Additional Topics:** Battle Logic, Armor and Protection, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController"
}

**Additional Topics:** Battle Logic, Armor and Protection, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController.removeHideReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController"
}

**Additional Topics:** Battle Logic, Armor and Protection, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController.spaceLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController"
}

**Additional Topics:** Battle Logic, Armor and Protection, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController"
}

**Additional Topics:** Battle Logic, Armor and Protection, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController.toggle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController"
}

**Additional Topics:** Battle Logic, Armor and Protection, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler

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

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__adjustImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, impulseDir, impulseValue, camera, impulsePosition, vehicleSensitivity, impulseReason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__canReceiveServerGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Aiming and Accuracy, Armor and Protection, Battle Logic

### gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__checkSections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__constructComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components

### gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__identifyVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__isModeSwitchInPrebattlePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Battle Modes and Scenarios

### gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__onArenaStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Battle Logic, Entities and Components, Armor and Protection, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Armor and Protection, Battle Logic

### gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__onVehicleMatrixBindingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isStatic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__setInitialControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Battle Modes and Scenarios

### gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__setupCtrls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler._readCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.activatePostmortem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.ctrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.ctrlModeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Battle Modes and Scenarios

### gui.armor_flashlight.battle_controller.AvatarInputHandler.ctrls

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.deactivatePostmortem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.enableDynamicCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Camera and View

### gui.armor_flashlight.battle_controller.AvatarInputHandler.enableHullLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.getAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Armor and Protection, Battle Logic

### gui.armor_flashlight.battle_controller.AvatarInputHandler.getAutorotation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.getDeathReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.getDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.getKillerVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Vehicles, Armor and Protection, Battle Logic

### gui.armor_flashlight.battle_controller.AvatarInputHandler.getMarkerPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.getTargeting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.handleAxisEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Events and Handlers, Armor and Protection, Battle Logic

### gui.armor_flashlight.battle_controller.AvatarInputHandler.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Events and Handlers, Controls and Input, Armor and Protection

### gui.armor_flashlight.battle_controller.AvatarInputHandler.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Events and Handlers, Controls and Input, Armor and Protection

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isATSPG

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isAllowToSwitchPositionOrFPV

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isCameraDynamic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Camera and View

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isControlModeChangeAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Battle Modes and Scenarios

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isDetached

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isDualGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isFlashBangAllowed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isGuiVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isHullLockEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isMagneticAimEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isObserverFPV

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Events and Handlers, Armor and Protection, Battle Logic

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isSPG

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isSniperStabilized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Aiming and Accuracy, Armor and Protection, Battle Logic

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isToControlModeSwitchEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Battle Modes and Scenarios

### gui.armor_flashlight.battle_controller.AvatarInputHandler.isTwinGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.notifyCameraChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Events and Handlers, Armor and Protection, Battle Logic

### gui.armor_flashlight.battle_controller.AvatarInputHandler.onControlModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Battle Modes and Scenarios

### gui.armor_flashlight.battle_controller.AvatarInputHandler.onExplosionImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, impulseValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Visual Effects

### gui.armor_flashlight.battle_controller.AvatarInputHandler.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worldPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.onObserverControlModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Events and Handlers, Armor and Protection, Battle Logic

### gui.armor_flashlight.battle_controller.AvatarInputHandler.onProjectileHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, caliber, sensitivity, isOwnShot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Ballistics and Shells, Battle Logic

### gui.armor_flashlight.battle_controller.AvatarInputHandler.onSpecificImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.onVehicleCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, impactVelocity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.onVehicleDeath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, exploded)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.onVehicleShaken

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.reloadDynamicSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.remoteCameraSender

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Camera and View

### gui.armor_flashlight.battle_controller.AvatarInputHandler.selectPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.setAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Armor and Protection, Battle Logic

### gui.armor_flashlight.battle_controller.AvatarInputHandler.setAutorotation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.setForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Battle Modes and Scenarios

### gui.armor_flashlight.battle_controller.AvatarInputHandler.setGUIVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.setKillerVehicleID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Vehicles, Armor and Protection, Battle Logic

### gui.armor_flashlight.battle_controller.AvatarInputHandler.setObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.showClientGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isShown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Aiming and Accuracy, Armor and Protection, Battle Logic

### gui.armor_flashlight.battle_controller.AvatarInputHandler.showServerGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isShown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Aiming and Accuracy, Armor and Protection, Battle Logic

### gui.armor_flashlight.battle_controller.AvatarInputHandler.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.switchAutorotation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.AvatarInputHandler.updateClientGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Aiming and Accuracy, Armor and Protection, Battle Logic

### gui.armor_flashlight.battle_controller.AvatarInputHandler.updateDualAccGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Aiming and Accuracy, Armor and Protection, Battle Logic

### gui.armor_flashlight.battle_controller.AvatarInputHandler.updateServerGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Aiming and Accuracy, Armor and Protection, Battle Logic

### gui.armor_flashlight.battle_controller.AvatarInputHandler.updateShootingStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, canShoot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.AvatarInputHandler"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.BATTLE_CTRL_ID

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

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.BINDING_ID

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

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.BitmaskHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "add", 
    "addIfNot", 
    "getSetBitIndexes", 
    "getSetBitsCount", 
    "hasAllBitsSet", 
    "hasAnyBitSet", 
    "isBitSet", 
    "iterateInt64SetBitsIndexes", 
    "iterateSetBitsIndexes", 
    "remove", 
    "removeIfHas"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.BitmaskHelper.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.BitmaskHelper"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.BitmaskHelper.addIfNot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.BitmaskHelper"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.BitmaskHelper.getSetBitIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.BitmaskHelper"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.BitmaskHelper.getSetBitsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.BitmaskHelper"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.BitmaskHelper.hasAllBitsSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.BitmaskHelper"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.BitmaskHelper.hasAnyBitSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.BitmaskHelper"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.BitmaskHelper.isBitSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, bitIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.BitmaskHelper"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.BitmaskHelper.iterateInt64SetBitsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.BitmaskHelper"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.BitmaskHelper.iterateSetBitsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.BitmaskHelper"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.BitmaskHelper.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.BitmaskHelper"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.BitmaskHelper.removeIfHas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.BitmaskHelper"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.CTRL_MODE_NAME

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

**Additional Topics:** Armor and Protection, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.armor_flashlight.battle_controller.GRAPHICS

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

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.GRAPHICS.getColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.GRAPHICS"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.GRAPHICS.getCustomColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.GRAPHICS"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.GRAPHICS.getScreenConstants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.GRAPHICS"
}

### gui.armor_flashlight.battle_controller.GUN_MARKER_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ARTY_HIT_ENABLED", 
    "CLIENT_MODE_ENABLED", 
    "CONTROL_ENABLED", 
    "SERVER_MODE_ENABLED", 
    "UNDEFINED", 
    "VIDEO_MODE_ENABLED"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

**Additional Topics:** Aiming and Accuracy, Armor and Protection, Battle Logic, Entities and Components

### gui.armor_flashlight.battle_controller.GUN_PIERCING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gunPiercing

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IArenaLoadController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "arenaLoadCompleted", 
    "getCtrlScope", 
    "spaceLoadCompleted", 
    "spaceLoadStarted", 
    "updateSpaceLoadProgress"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

**Additional Topics:** Battle Logic, Armor and Protection, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IArenaLoadController.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.IArenaLoadController"
}

**Additional Topics:** Battle Logic, Armor and Protection, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IArenaLoadController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.IArenaLoadController"
}

**Additional Topics:** Battle Logic, Armor and Protection, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IArenaLoadController.spaceLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.IArenaLoadController"
}

**Additional Topics:** Battle Logic, Armor and Protection, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IArenaLoadController.spaceLoadStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.IArenaLoadController"
}

**Additional Topics:** Battle Logic, Armor and Protection, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IArenaLoadController.updateSpaceLoadProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.IArenaLoadController"
}

**Additional Topics:** Battle Logic, Armor and Protection, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IArmorFlashlightBattleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "addHideReason", 
    "removeHideReason", 
    "toggle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Armor and Protection, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IArmorFlashlightBattleController.addHideReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.IArmorFlashlightBattleController"
}

**Additional Topics:** Battle Logic, Armor and Protection, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IArmorFlashlightBattleController.removeHideReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.IArmorFlashlightBattleController"
}

**Additional Topics:** Battle Logic, Armor and Protection, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IArmorFlashlightBattleController.toggle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.IArmorFlashlightBattleController"
}

**Additional Topics:** Battle Logic, Armor and Protection, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IBattleSessionProvider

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

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Armor and Protection, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider"
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Armor and Protection, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Armor and Protection, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider"
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Armor and Protection, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider"
}

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Client-Server Communication, Entities and Components

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Armor and Protection, Battle Logic, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.IBattleSessionProvider"
}

**Additional Topics:** Armor and Protection, Battle Logic, Visual Effects, Entities and Components

### gui.armor_flashlight.battle_controller.ISettingsCore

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

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore"
}

### gui.armor_flashlight.battle_controller.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore"
}

**Additional Topics:** Armor and Protection, Battle Logic, Client-Server Communication, Entities and Components

### gui.armor_flashlight.battle_controller.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.ISettingsCore"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vector3

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vector3"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 154, 
  "attribute_names": [
    "_Vehicle__appearanceCache", 
    "_Vehicle__checkDelayedRespawn", 
    "_Vehicle__getCollisionComponent", 
    "_Vehicle__getDynamicImpulse", 
    "_Vehicle__getImpulse", 
    "_Vehicle__initAdditionalFilters", 
    "_Vehicle__logVehicle", 
    "_Vehicle__onActivateAppearance", 
    "_Vehicle__onAppearanceReady", 
    "_Vehicle__onCreateAppearanceComponents", 
    "_Vehicle__onVehicleDeath", 
    "_Vehicle__onVehicleInfoAdded", 
    "_Vehicle__resetAppearance", 
    "_Vehicle__setDamageStickers", 
    "_Vehicle__settingsCore", 
    "_Vehicle__showDynamicCollisionEffect", 
    "_Vehicle__showStaticCollisionEffect", 
    "_Vehicle__specialSounds", 
    "_Vehicle__startWGPhysics", 
    "_Vehicle__stopExtras", 
    "_Vehicle__stopWGPhysics", 
    "_Vehicle__updateCachedStunInfo", 
    "_Vehicle__updateModifiers", 
    "_isDestructibleMayBeBroken", 
    "activeGunIndexes", 
    "addCameraCollider", 
    "addModel", 
    "battleModifiers", 
    "calcMaxComponentIdx", 
    "cameraTargetMatrix", 
    "changeVehicleExtrasSetting", 
    "collideSegmentExt", 
    "confirmTurretDetachment", 
    "deferredRespawnVehicle", 
    "delModel", 
    "drawEdge", 
    "dualGunIndex", 
    "events", 
    "getAimParams", 
    "getBounds", 
    "getDescr", 
    "getExtraHitPoint", 
    "getGunBurstParams", 
    "getMasterVehID", 
    "getMatinfo", 
    "getOptionalDevices", 
    "getServerGunAngles", 
    "getSiegeSwitchTimeLeft", 
    "getSpeed", 
    "getStunInfo", 
    "getVehicleMechanicComponent", 
    "getVseContextInstance", 
    "guiSessionProvider", 
    "hasMovingFlags", 
    "hasSpeedometer", 
    "isAlive", 
    "isEnteringWorld", 
    "isMainMultiGun", 
    "isOnFire", 
    "isPitchHullAimingAvailable", 
    "isPlayerTeam", 
    "isPostmortemViewPointDefined", 
    "isScout", 
    "isTrackWithinTrack", 
    "isTurretDetached", 
    "isTurretDetachmentConfirmationNeeded", 
    "isTurretMarkedForDetachment", 
    "isWheeledTech", 
    "label", 
    "lobbyContext", 
    "maxHealth", 
    "notifyInputKeysDown", 
    "onActiveDualGunChanged", 
    "onArenaDestroyed", 
    "onDebuffEffectApplied", 
    "onDestroy", 
    "onDynamicComponentCreated", 
    "onDynamicComponentDestroyed", 
    "onEnterWorld", 
    "onExtraHitted", 
    "onHealthChanged", 
    "onLeaveWorld", 
    "onPushed", 
    "onSiegeStateUpdated", 
    "onStaticCollision", 
    "onVehiclePickup", 
    "quickShellChangerIsActive", 
    "refreshNationalVoice", 
    "reload", 
    "removeCameraCollider", 
    "removeEdge", 
    "resetProperties", 
    "respawnVehicle", 
    "set_burnoutLevel", 
    "set_crewCompactDescrs", 
    "set_customRoleSlotTypeId", 
    "set_damageStickers", 
    "set_disabledSwitches", 
    "set_dotEffect", 
    "set_engineMode", 
    "set_enhancements", 
    "set_gunAnglesPacked", 
    "set_health", 
    "set_isBlockingCapture", 
    "set_isCrewActive", 
    "set_isHidden", 
    "set_isSpeedCapturing", 
    "set_isStrafing", 
    "set_onRespawnReloadTimeFactor", 
    "set_perks", 
    "set_perksRibbonNotify", 
    "set_postmortemViewPointName", 
    "set_publicInfo", 
    "set_publicStateModifiers", 
    "set_quickShellChangerFactor", 
    "set_remoteCamera", 
    "set_setups", 
    "set_setupsIndexes", 
    "set_siegeState", 
    "set_steeringAngles", 
    "set_stunInfo", 
    "set_vehPostProgression", 
    "set_wheelsScroll", 
    "set_wheelsState", 
    "show", 
    "showAmmoBayEffect", 
    "showCollisionEffect", 
    "showDamageFromExplosion", 
    "showDamageFromShot", 
    "showRammingEffect", 
    "showShooting", 
    "showSplashHitEffect", 
    "showVehicleCollisionEffect", 
    "speedInfo", 
    "startGUIVisual", 
    "startVisual", 
    "stopGUIVisual", 
    "stopVisual", 
    "turnoffThrottle", 
    "twinGunIndexes", 
    "typeCompDescr", 
    "updateLaserSight", 
    "updateStunInfo", 
    "updateTimeBetweenShots", 
    "wheelsScrollFilters", 
    "wheelsScrollSmoothed", 
    "wheelsSteeringFilters", 
    "wheelsSteeringSmoothed"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "cgf_script.entity_dyn_components.BWEntitiyComponentTracker", 
    "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent"
  ]
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__checkDelayedRespawn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__getCollisionComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__getDynamicImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed, maxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__getImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, speed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__initAdditionalFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__logVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, logger, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__onActivateAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Vehicle Customization, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__onAppearanceReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appearance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Vehicle Customization, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__onCreateAppearanceComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__onVehicleDeath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__onVehicleInfoAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Vehicles, Armor and Protection, Battle Logic, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__resetAppearance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Vehicle Customization, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__setDamageStickers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Damage and Destruction, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__showDynamicCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Visual Effects, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__showStaticCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Visual Effects, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__startWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__stopExtras

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__stopWGPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__updateCachedStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, endTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle._Vehicle__updateModifiers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, addedExtras, removedExtras)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle._isDestructibleMayBeBroken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.activeGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.addCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Camera and View, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.addModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.calcMaxComponentIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.cameraTargetMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Camera and View, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.changeVehicleExtrasSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraName, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.collideSegmentExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startPoint, endPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.confirmTurretDetachment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.deferredRespawnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicleObj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.delModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.drawEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.dualGunIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.getAimParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.getBounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.getDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respawnCompactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.getExtraHitPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.getGunBurstParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.getMasterVehID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.getMatinfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, partIndex, matKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.getOptionalDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.getServerGunAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Client-Server Communication, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.getSiegeSwitchTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.getSpeed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.getStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.getVehicleMechanicComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.getVseContextInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contextName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.hasMovingFlags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.hasSpeedometer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.isEnteringWorld

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.isMainMultiGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.isOnFire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.isPitchHullAimingAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Aiming and Accuracy, Armor and Protection, Battle Logic, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.isPlayerTeam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.isPostmortemViewPointDefined

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

### gui.armor_flashlight.battle_controller.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.isTurretDetached

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.isTurretDetachmentConfirmationNeeded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.isTurretMarkedForDetachment

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.label

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.maxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Damage and Destruction, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.notifyInputKeysDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, movementDir, rotationDir, handbrakeFired)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.onActiveDualGunChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dualGunIndex, switchTimes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.onArenaDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Battle Logic, Armor and Protection, Damage and Destruction, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.onDebuffEffectApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, applied)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Visual Effects, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Damage and Destruction, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.onDynamicComponentCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.onDynamicComponentDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.onExtraHitted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, extraIndex, hitPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.onHealthChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Damage and Destruction, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.onPushed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, z)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.onSiegeStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState, timeToNextMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.onStaticCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.onVehiclePickup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.quickShellChangerIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Ballistics and Shells, Battle Logic, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.refreshNationalVoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Sound and Audio, Battle Logic, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.removeCameraCollider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Camera and View, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.removeEdge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.resetProperties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.respawnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.set_burnoutLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.set_crewCompactDescrs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Crew and Skills, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.set_customRoleSlotTypeId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.set_damageStickers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Damage and Destruction, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.set_disabledSwitches

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.set_dotEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Visual Effects, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.set_engineMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Battle Modes and Scenarios, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.set_enhancements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.set_gunAnglesPacked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.set_health

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Damage and Destruction, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.set_isBlockingCapture

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.set_isCrewActive

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Crew and Skills, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.set_isHidden

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.set_isSpeedCapturing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.set_isStrafing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.set_onRespawnReloadTimeFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _None)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.set_perks

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Crew and Skills, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.set_perksRibbonNotify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Crew and Skills, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.set_postmortemViewPointName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

### gui.armor_flashlight.battle_controller.Vehicle.set_publicInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.set_publicStateModifiers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.set_quickShellChangerFactor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Ballistics and Shells, Battle Logic, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.set_remoteCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Camera and View, Client-Server Communication

### gui.armor_flashlight.battle_controller.Vehicle.set_setups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.set_setupsIndexes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.set_siegeState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.set_steeringAngles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.set_stunInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.set_vehPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.set_wheelsScroll

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.set_wheelsState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.showAmmoBayEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Visual Effects, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.showCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Visual Effects, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.showDamageFromExplosion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Damage and Destruction, Visual Effects

### gui.armor_flashlight.battle_controller.Vehicle.showDamageFromShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Damage and Destruction, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.showRammingEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, energy, speedDiff, point)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Visual Effects, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.showShooting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.showSplashHitEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, effectsIndex, damageFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Visual Effects, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.showVehicleCollisionEffect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Visual Effects, Entities and Components

### gui.armor_flashlight.battle_controller.Vehicle.speedInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.startGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.startVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.stopGUIVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.stopVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.turnoffThrottle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.twinGunIndexes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.typeCompDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.updateLaserSight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isTakesAim, beamMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.updateStunInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.updateTimeBetweenShots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.wheelsScrollFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.wheelsScrollSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.wheelsSteeringFilters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller.Vehicle.wheelsSteeringSmoothed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.armor_flashlight.battle_controller.Vehicle"
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller._collisionIsBad

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (collision, myTeam)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller._inputIsBad

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (handler)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

### gui.armor_flashlight.battle_controller._logger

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

**Additional Topics:** Armor and Protection, Battle Logic, Entities and Components, Equipment and Consumables

## Relationships

- gui.armor_flashlight.battle_controller - **IMPORTS** -> armor_flashlight (Runtime module namespace reference)
- gui.armor_flashlight.battle_controller.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.ISettingsCore - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.ISettingsCore.isReady (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.ISettingsCore - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ISettingsCore.applySetting (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ISettingsCore.fini (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.ISettingsCore - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ISettingsCore.packSettings (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ISettingsCore.clear (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.ISettingsCore - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ISettingsCore.init (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ISettingsCore.getSetting (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.ISettingsCore.storages (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.ISettingsCore.options (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.ISettingsCore - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ISettingsCore.applySettings (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ISettingsCore - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IArmorFlashlightBattleController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.IArmorFlashlightBattleController - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IArmorFlashlightBattleController.addHideReason (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IArmorFlashlightBattleController - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IArmorFlashlightBattleController.toggle (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IArmorFlashlightBattleController - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IArmorFlashlightBattleController.removeHideReason (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.GUN_MARKER_FLAG - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.BINDING_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.Vector3 - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vector3.set (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vector3.flatDistTo (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vector3.distTo (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vector3.pitch (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vector3 - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vector3.distSqrTo (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vector3.cross2D (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vector3.scale (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vector3.angle (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vector3.setVector (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vector3.yaw (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vector3 - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vector3.getVector (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vector3.isZero (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vector3.lengthSquared (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vector3 - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vector3.tuple (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vector3.normalise (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vector3.setPitchYaw (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vector3.isReference (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vector3 - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vector3.z (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vector3 - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vector3.list (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vector3.signedAngle (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vector3.flatDistSqrTo (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vector3 - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vector3.length (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vector3 - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vector3.y (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vector3 - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vector3.x (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vector3 - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vector3.dot (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController - **INHERITS** -> gui.armor_flashlight.interfaces.IArmorFlashlightBattleController (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController.addHideReason (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._ArmorFlashlightBattleController__updateArmorFlashlightSingletonVisibility (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController.spaceLoadCompleted (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._onSettingsChanged (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController.removeHideReason (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._onArenaVehicleKilled (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._updateVisibilityState (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController.toggle (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController.stopControl (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._setShootingParams (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._resolveTargetTank (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._unsubscribeFromBattleSessionEvents (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._startFlashlight (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._hide (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._stopFlashlight (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController.getControllerID (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._setSettings (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._subscribeToBattleSessionEvents (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ArmorFlashlightBattleController._onCrosshairViewChanged (Runtime class dictionary)
- gui.armor_flashlight.battle_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **INHERITS** -> components_base.component_controller.ComponentController (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.getMarkerPoint (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.handleAxisEvent (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.setKillerVehicleID (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.onVehicleDeath (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.isHullLockEnabled (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__setInitialControlMode (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.notifyCameraChanged (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.selectPlayer (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.getAutorotation (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__setupCtrls (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.getDesiredShotPoint (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.start (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.isMagneticAimEnabled (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.isStarted (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__canReceiveServerGunMarker (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.showServerGunMarker (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.enableDynamicCamera (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.activatePostmortem (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.isControlModeChangeAllowed (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.isAllowToSwitchPositionOrFPV (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.ctrls (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.onSpecificImpulse (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.getKillerVehicleID (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.updateDualAccGunMarker (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.stop (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.updateClientGunMarker (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__onSettingsChanged (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__isModeSwitchInPrebattlePossible (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.getTargeting (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.isCameraDynamic (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__checkSections (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.onVehicleCollision (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.isSniperStabilized (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.switchAutorotation (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.onProjectileHit (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.setAutorotation (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.isTwinGun (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.handleKeyEvent (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.ctrl (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.handleMouseEvent (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.movingToRespawnBase (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.setAimingMode (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.updateServerGunMarker (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.getAimingMode (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.onVehicleShaken (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.enableHullLock (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.reloadDynamicSettings (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.isFlashBangAllowed (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.isToControlModeSwitchEnabled (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__onVehicleMatrixBindingChanged (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.isDetached (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.setForcedGuiControlMode (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__onRecreateDevice (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.setGUIVisible (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.onControlModeChanged (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler._readCfg (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.setObservedVehicle (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.getDeathReason (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.isSPG (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.onObserverControlModeChanged (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.updateShootingStatus (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.onExplosionImpulse (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.remoteCameraSender (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.isObserverFPV (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.isGuiVisible (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__identifyVehicleType (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.prerequisites (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__adjustImpulse (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.onMinimapClicked (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.showClientGunMarkers (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.isATSPG (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__constructComponents (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler._AvatarInputHandler__onArenaStarted (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.ctrlModeName (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.deactivatePostmortem (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.AvatarInputHandler.isDualGun (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.IArenaLoadController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.IArenaLoadController - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IArenaLoadController.spaceLoadStarted (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IArenaLoadController - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IArenaLoadController.getCtrlScope (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IArenaLoadController - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IArenaLoadController.arenaLoadCompleted (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IArenaLoadController - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IArenaLoadController.spaceLoadCompleted (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IArenaLoadController - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IArenaLoadController.updateSpaceLoadProgress (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.BitmaskHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.BitmaskHelper - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.BitmaskHelper.getSetBitIndexes (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.BitmaskHelper - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.BitmaskHelper.getSetBitsCount (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.BitmaskHelper - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.BitmaskHelper.hasAllBitsSet (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.BitmaskHelper - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.BitmaskHelper.iterateInt64SetBitsIndexes (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.BitmaskHelper - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.BitmaskHelper.remove (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.BitmaskHelper - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.BitmaskHelper.add (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.BitmaskHelper - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.BitmaskHelper.isBitSet (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.BitmaskHelper - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.BitmaskHelper.removeIfHas (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.BitmaskHelper - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.BitmaskHelper.hasAnyBitSet (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.BitmaskHelper - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.BitmaskHelper.addIfNot (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.BitmaskHelper - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.BitmaskHelper.iterateSetBitsIndexes (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.GRAPHICS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.GRAPHICS - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.GRAPHICS.getColorSettings (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.GRAPHICS - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.GRAPHICS - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.GRAPHICS.getScreenConstants (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **INHERITS** -> BigWorld.Entity (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.Vehicle - **INHERITS** -> cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.Vehicle - **INHERITS** -> vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_publicStateModifiers (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_remoteCamera (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.show (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.stopGUIVisual (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_quickShellChangerFactor (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.confirmTurretDetachment (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vehicle.hasSpeedometer (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.showDamageFromShot (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.resetProperties (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_dotEffect (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.getMasterVehID (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle._Vehicle__getCollisionComponent (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_isBlockingCapture (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vehicle.speedInfo (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.showSplashHitEffect (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.onExtraHitted (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_health (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_enhancements (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.showCollisionEffect (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.startGUIVisual (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.getSpeed (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_engineMode (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.getStunInfo (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle._Vehicle__stopExtras (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.showAmmoBayEffect (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vehicle.isPlayerTeam (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.reload (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_publicInfo (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_perks (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_vehPostProgression (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.onDynamicComponentDestroyed (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.showRammingEffect (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle._Vehicle__setDamageStickers (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.notifyInputKeysDown (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vehicle.isMainMultiGun (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_damageStickers (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle._isDestructibleMayBeBroken (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.isPitchHullAimingAvailable (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.collideSegmentExt (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vehicle.cameraTargetMatrix (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.onVehiclePickup (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vehicle.label (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.getDescr (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_setupsIndexes (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vehicle.twinGunIndexes (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_setups (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle._Vehicle__onAppearanceReady (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle._Vehicle__resetAppearance (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.addModel (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.onStaticCollision (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.getVseContextInstance (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle._Vehicle__stopWGPhysics (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle._Vehicle__startWGPhysics (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_stunInfo (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.respawnVehicle (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_burnoutLevel (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_disabledSwitches (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.changeVehicleExtrasSetting (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_isCrewActive (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle._Vehicle__initAdditionalFilters (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_wheelsScroll (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle._Vehicle__onVehicleDeath (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.turnoffThrottle (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vehicle.isTurretDetached (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle._Vehicle__getDynamicImpulse (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.getMatinfo (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.getAimParams (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.getExtraHitPoint (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.getSiegeSwitchTimeLeft (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.onEnterWorld (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.calcMaxComponentIdx (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_isSpeedCapturing (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.onDynamicComponentCreated (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vehicle.maxHealth (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_isStrafing (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.delModel (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.getServerGunAngles (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vehicle.hasMovingFlags (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_customRoleSlotTypeId (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_crewCompactDescrs (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.isAlive (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.stopVisual (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.showDamageFromExplosion (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle._Vehicle__updateModifiers (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.showVehicleCollisionEffect (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.removeCameraCollider (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vehicle.wheelsScrollFilters (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.showShooting (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vehicle.wheelsSteeringFilters (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.startVisual (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vehicle.dualGunIndex (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.updateTimeBetweenShots (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vehicle.quickShellChangerIsActive (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.onArenaDestroyed (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.onPushed (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.isOnFire (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_steeringAngles (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.onDebuffEffectApplied (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.onHealthChanged (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.updateStunInfo (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_siegeState (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vehicle.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.addCameraCollider (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_gunAnglesPacked (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vehicle.wheelsSteeringSmoothed (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.getGunBurstParams (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vehicle.isScout (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle._Vehicle__logVehicle (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vehicle.activeGunIndexes (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vehicle.typeCompDescr (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_isHidden (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_wheelsState (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_perksRibbonNotify (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vehicle.wheelsScrollSmoothed (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.refreshNationalVoice (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vehicle.events (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.updateLaserSight (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.removeEdge (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.deferredRespawnVehicle (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.getVehicleMechanicComponent (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle._Vehicle__getImpulse (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle._Vehicle__onActivateAppearance (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.getBounds (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vehicle.battleModifiers (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vehicle.isPostmortemViewPointDefined (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.drawEdge (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.onSiegeStateUpdated (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.set_postmortemViewPointName (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.Vehicle.isEnteringWorld (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.onActiveDualGunChanged (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.onLeaveWorld (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.onDestroy (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.Vehicle - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.Vehicle.getOptionalDevices (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ArmorFlashlight - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.armor_flashlight.battle_controller - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.start (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.armor_flashlight.battle_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.armor_flashlight.battle_controller.ArmorFlashlightHideReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.armor_flashlight.battle_controller - **IMPORTS** -> CGF (Runtime module namespace reference)
- gui.armor_flashlight.battle_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.armor_flashlight.battle_controller.CROSSHAIR_VIEW_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.armor_flashlight.battle_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.armor_flashlight.battle_controller - **IMPORTS** -> AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- gui.armor_flashlight.battle_controller.GUN_MARKER_TYPE - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- gui.armor_flashlight.battle_controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS.init (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS.checkAny (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS.get (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS.check (Runtime class dictionary)
- gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS - **DECLARES_METHOD** -> gui.armor_flashlight.battle_controller.ARENA_BONUS_TYPE_CAPS.checkAll (Runtime class dictionary)