# gui.Scaleform.daapi.view.battle.shared.minimap.common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.minimap.common
- **Objects:** 215
- **Updated:** 2026-12-02 11:00:50

## Objects

### gui.Scaleform.daapi.view.battle.shared.minimap.common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "AvatarInputHandler", 
    "BaseAreaMarkerEntriesPlugin", 
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "EntriesPlugin", 
    "IBattleSessionProvider", 
    "IPlugin", 
    "ISettingsCore", 
    "IntervalPlugin", 
    "MinimapPluginsCollection", 
    "PluginsCollection", 
    "SimplePlugin", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "entries", 
    "partial", 
    "settings", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler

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

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__adjustImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, impulseDir, impulseValue, camera, impulsePosition, vehicleSensitivity, impulseReason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__canReceiveServerGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__checkSections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__constructComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__identifyVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__isModeSwitchInPrebattlePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__onArenaStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__onVehicleMatrixBindingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isStatic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__setInitialControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__setupCtrls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._readCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.activatePostmortem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.ctrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.ctrlModeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.ctrls

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.deactivatePostmortem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.enableDynamicCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.enableHullLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.getAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.getAutorotation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.getDeathReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.getDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.getKillerVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.getMarkerPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.getTargeting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.handleAxisEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

**Additional Topics:** Events and Handlers, Controls and Input

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.handleMouseEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

**Additional Topics:** Events and Handlers, Controls and Input

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isATSPG

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isAllowToSwitchPositionOrFPV

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isCameraDynamic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isControlModeChangeAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isDetached

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isDualGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isFlashBangAllowed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isGuiVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isHullLockEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isMagneticAimEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isObserverFPV

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isSPG

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isSniperStabilized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isToControlModeSwitchEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isTwinGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.notifyCameraChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onControlModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onExplosionImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, impulseValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worldPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onObserverControlModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onProjectileHit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, caliber, sensitivity, isOwnShot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onSpecificImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onVehicleCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, impactVelocity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onVehicleDeath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, exploded)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onVehicleShaken

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.prerequisites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.reloadDynamicSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.remoteCameraSender

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.selectPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.setAimingMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

**Additional Topics:** Aiming and Accuracy

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.setAutorotation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.setForcedGuiControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.setGUIVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.setKillerVehicleID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.setObservedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.showClientGunMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isShown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.showServerGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isShown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.switchAutorotation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.updateClientGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.updateDualAccGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.updateServerGunMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gunMarkerInfo, supportMarkersInfo, relaxTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.updateShootingStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, canShoot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "createMarker", 
    "deleteMarker", 
    "invoke", 
    "setActive", 
    "setMatrix", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin"
  ]
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin.createMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, symbol, container, matrix, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin.deleteMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, name, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin.setActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin.setMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.minimap.common.CTRL_MODE_NAME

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

### gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_addEntryEx", 
    "_clazz", 
    "_delEntryEx", 
    "_entries", 
    "_invokeEx", 
    "_setActiveEx", 
    "_setMatrixEx", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin._addEntryEx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin._delEntryEx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin._invokeEx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, name, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin._setActiveEx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin._setMatrixEx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin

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

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.parentObj

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.setAllMarkersActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin"
}

**Additional Topics:** Battle Interface and HUD

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore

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

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_IntervalPlugin__callbackIDs", 
    "_clearAllCallbacks", 
    "_clearCallback", 
    "_handleCallback", 
    "_isCallbackExisting", 
    "_killOtherCallbacks", 
    "_setCallback", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin._clearAllCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin._clearCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin._handleCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin._isCallbackExisting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin._killOtherCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin._setCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, interval)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_MinimapPluginsCollection__onCameraChanged", 
    "_MinimapPluginsCollection__onSettingsChanged", 
    "applyNewSize", 
    "initControlMode", 
    "onMinimapClicked", 
    "setSettings", 
    "settingsCore", 
    "start", 
    "stop", 
    "updateControlMode", 
    "updateSettings"
  ], 
  "bases": [
    "gui.shared.utils.plugins.PluginsCollection"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection._MinimapPluginsCollection__onCameraChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection._MinimapPluginsCollection__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.applyNewSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sizeIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.initControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, available)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, buttonIdx, minimapScaleIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.updateControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_PluginsCollection__initArgs", 
    "_PluginsCollection__parentObjRef", 
    "_PluginsCollection__plugins", 
    "_invoke", 
    "addPlugins", 
    "fini", 
    "getPlugin", 
    "init", 
    "removePlugins", 
    "reset", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "gui.shared.utils.plugins.IPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection._invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.addPlugins

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.getPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.removePlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_addEntry", 
    "_arenaDP", 
    "_arenaVisitor", 
    "_ctrlMode", 
    "_ctrlVehicleID", 
    "_delEntry", 
    "_invoke", 
    "_isInArcadeMode", 
    "_isInArtyMode", 
    "_isInFreeCamMode", 
    "_isInPostmortemMode", 
    "_isInRespawnDeath", 
    "_isInStrategicMode", 
    "_isInVideoMode", 
    "_isVehicleSelection", 
    "_move", 
    "_playSound2D", 
    "_setActive", 
    "_setMatrix", 
    "applyNewSize", 
    "fini", 
    "init", 
    "initControlMode", 
    "onMinimapClicked", 
    "sessionProvider", 
    "setSettings", 
    "settingsCore", 
    "updateControlMode", 
    "updateSettings"
  ], 
  "bases": [
    "gui.shared.utils.plugins.IPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._addEntry

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._delEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, name, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isInArcadeMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isInArtyMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isInFreeCamMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isInPostmortemMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isInRespawnDeath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isInStrategicMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isInVideoMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isVehicleSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._move

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._playSound2D

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._setActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._setMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.applyNewSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sizeIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor, arenaDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.initControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, available)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, buttonIdx, minimapScaleIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.updateControlMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.updateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
}

### gui.Scaleform.daapi.view.battle.shared.minimap.common.partial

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

## Relationships

- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin - **INHERITS** -> gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._move (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isInPostmortemMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isInVideoMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.updateControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isInStrategicMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.applyNewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isInArcadeMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._invoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isInRespawnDeath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.updateSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.onMinimapClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin.initControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._setMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isVehicleSelection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isInFreeCamMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._delEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._playSound2D (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._addEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin._isInArtyMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.setAllMarkersActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.parentObj (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin._setActiveEx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin._addEntryEx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin._delEntryEx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin._invokeEx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin._setMatrixEx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.minimap.entries (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin.invoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin.setMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin.deleteMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin.createMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.BaseAreaMarkerEntriesPlugin.setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **INHERITS** -> components_base.component_controller.ComponentController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.getMarkerPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.handleAxisEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.setKillerVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onVehicleDeath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isHullLockEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__setInitialControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.notifyCameraChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.selectPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.getAutorotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__setupCtrls (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.getDesiredShotPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isMagneticAimEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__canReceiveServerGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.showServerGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.enableDynamicCamera (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.activatePostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isControlModeChangeAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isAllowToSwitchPositionOrFPV (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.ctrls (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onSpecificImpulse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.getKillerVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.updateDualAccGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.updateClientGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__isModeSwitchInPrebattlePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.getTargeting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isCameraDynamic (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__checkSections (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onVehicleCollision (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isSniperStabilized (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.switchAutorotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onProjectileHit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.setAutorotation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isTwinGun (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.handleKeyEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.ctrl (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.handleMouseEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.setAimingMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.updateServerGunMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.getAimingMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onVehicleShaken (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.enableHullLock (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.reloadDynamicSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isFlashBangAllowed (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isToControlModeSwitchEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__onVehicleMatrixBindingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isDetached (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.setForcedGuiControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__onRecreateDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.setGUIVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onControlModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._readCfg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.setObservedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.getDeathReason (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isSPG (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onObserverControlModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.updateShootingStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onExplosionImpulse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.remoteCameraSender (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isObserverFPV (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isGuiVisible (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__identifyVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.prerequisites (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__adjustImpulse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.onMinimapClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.showClientGunMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isATSPG (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__constructComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler._AvatarInputHandler__onArenaStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.ctrlModeName (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.deactivatePostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.AvatarInputHandler.isDualGun (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection - **INHERITS** -> gui.shared.utils.plugins.PluginsCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.updateControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.onMinimapClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection._MinimapPluginsCollection__onCameraChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.initControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.applyNewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection._MinimapPluginsCollection__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.MinimapPluginsCollection.updateSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin._setCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin._clearAllCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin._killOtherCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin._clearCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin._handleCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IntervalPlugin._isCallbackExisting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.minimap.common - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection - **INHERITS** -> gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.addPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.getPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection._invoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.minimap.common.PluginsCollection.removePlugins (Runtime class dictionary)