# AvatarInputHandler.DynamicCameras.ArcadeCamera

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Aiming and Accuracy
- **Identifier:** REPL://module/AvatarInputHandler.DynamicCameras.ArcadeCamera
- **Objects:** 350
- **Updated:** 2026-12-02 10:56:38

## Objects

### AvatarInputHandler.DynamicCameras.ArcadeCamera

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 68, 
  "attribute_names": [
    "AccelerationSmoother", 
    "AccountSettings", 
    "AimingSystems", 
    "ArcadeAimingSystem", 
    "ArcadeAimingSystemRemote", 
    "ArcadeCamera", 
    "ArcadeCameraEpic", 
    "ArcadeCameraState", 
    "BattleReplay", 
    "BigWorld", 
    "CONTROLS", 
    "CallbackDelayer", 
    "CameraDynamicConfig", 
    "CameraWithSettings", 
    "CollideAnimatorEasing", 
    "CollisionVolumeGroup", 
    "ENABLE_INPUT_ROTATION_INERTIA", 
    "EScrollDir", 
    "EXPONENTIAL_EASING", 
    "FovExtended", 
    "GAME", 
    "GUI", 
    "ISettingsCache", 
    "ImpulseReason", 
    "KeySensor", 
    "Keys", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "Math", 
    "Matrix", 
    "MinMax", 
    "OverScrollProtector", 
    "Settings", 
    "TimeDeltaMeter", 
    "VOLUME_GROUPS_NAMES", 
    "Vector2", 
    "Vector3", 
    "Vector4", 
    "ZoomStateSwitcher", 
    "_COLLIDE_ANIM_DIST", 
    "_COLLIDE_ANIM_INTERVAL", 
    "_DEFAULT_ZOOM_DURATION", 
    "_INERTIA_EASING", 
    "_InputInertia", 
    "_logger", 
    "absolute_import", 
    "aih_global_binding", 
    "calcYawPitchDelta", 
    "cameras", 
    "constants", 
    "createOscillatorFromSection", 
    "dependency", 
    "division", 
    "event_dispatcher", 
    "getCameraAsSettingsHolder", 
    "logging", 
    "math", 
    "math_utils", 
    "namedtuple", 
    "readFloat", 
    "readVec2", 
    "refineVehicleMProv"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_AccelerationSmoother__setMaxAllowedAcc", 
    "acceleration", 
    "hasChangedDirection", 
    "maxAllowedAcceleration", 
    "reset", 
    "timeLapsed", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother._AccelerationSmoother__setMaxAllowedAcc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother.acceleration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother.hasChangedDirection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother.maxAllowedAcceleration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother.timeLapsed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Camera and View, Entities and Components

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Camera and View, Entities and Components

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Battle Logic, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Battle Logic, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Controls and Input, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Battle Logic, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Battle Logic, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "addVolumeGroup", 
    "adjustDistanceFromFocus", 
    "aimMatrix", 
    "cursorShouldCheckCollisions", 
    "distanceFromFocus", 
    "enable", 
    "focusOnPos", 
    "getDesiredShotPoint", 
    "getPivotSettings", 
    "getShotPoint", 
    "getThirdPersonShotPoint", 
    "getZoom", 
    "handleMovement", 
    "idealMatrix", 
    "initAdvancedCollider", 
    "pitch", 
    "positionAboveVehicleProv", 
    "setAimingLimits", 
    "setAnglesRange", 
    "setDynamicCollisions", 
    "setMinDistanceForShotPointCalc", 
    "setPivotSettings", 
    "update", 
    "vehicleMProv", 
    "yaw"
  ], 
  "bases": [
    "BigWorld.IAimingSystem"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.addVolumeGroup

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

addVolumeGroup(self: BigWorld.ArcadeAimingSystem, arg0: ColliderVolumeGroup) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.adjustDistanceFromFocus

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

adjustDistanceFromFocus(self: BigWorld.ArcadeAimingSystem, arg0: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.aimMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.cursorShouldCheckCollisions

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cursorShouldCheckCollisions(self: BigWorld.ArcadeAimingSystem, shouldCheckCollisions: bool = True) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.distanceFromFocus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.enable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

enable(self: BigWorld.ArcadeAimingSystem, targetPos: Optional[Vector3] = None, turretYaw: Optional[float] = None, gunPitch: Optional[float] = None) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.focusOnPos

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

focusOnPos(self: BigWorld.ArcadeAimingSystem, arg0: Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.getDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getDesiredShotPoint(self: BigWorld.ArcadeAimingSystem) -> Optional[Vector3]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.getPivotSettings

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getPivotSettings(self: BigWorld.ArcadeAimingSystem) -> Tuple[float, float]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.getShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getShotPoint(self: BigWorld.ArcadeAimingSystem) -> Optional[Vector3]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.getThirdPersonShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getThirdPersonShotPoint(self: BigWorld.ArcadeAimingSystem) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

**Additional Topics:** Camera and View, BigWorld Engine, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.getZoom

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getZoom(self: BigWorld.ArcadeAimingSystem) -> Optional[float]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.handleMovement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

handleMovement(self: BigWorld.ArcadeAimingSystem, arg0: float, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.idealMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.initAdvancedCollider

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

initAdvancedCollider(self: BigWorld.ArcadeAimingSystem, arg0: float, arg1: float, arg2: float, arg3: float, arg4: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.positionAboveVehicleProv

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.setAimingLimits

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setAimingLimits(self: BigWorld.ArcadeAimingSystem, limits: Optional[Vector2] = None) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.setAnglesRange

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setAnglesRange(self: BigWorld.ArcadeAimingSystem, arg0: Tuple[float, float]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.setDynamicCollisions

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setDynamicCollisions(self: BigWorld.ArcadeAimingSystem, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.setMinDistanceForShotPointCalc

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setMinDistanceForShotPointCalc(self: BigWorld.ArcadeAimingSystem, distance: Optional[float] = None) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.setPivotSettings

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPivotSettings(self: BigWorld.ArcadeAimingSystem, arg0: float, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.update

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

update(self: BigWorld.ArcadeAimingSystem, arg0: float) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.vehicleMProv

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystemRemote

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "handleMovement", 
    "update"
  ], 
  "bases": [
    "BigWorld.ArcadeAimingSystem"
  ]
}

**Additional Topics:** Camera and View, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystemRemote.handleMovement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

handleMovement(self: BigWorld.ArcadeAimingSystemRemote, arg0: float, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystemRemote"
}

**Additional Topics:** BigWorld Engine, Camera and View, Client-Server Communication, Entities and Components

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystemRemote.update

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

update(self: BigWorld.ArcadeAimingSystemRemote, arg0: float) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystemRemote"
}

**Additional Topics:** BigWorld Engine, Camera and View, Client-Server Communication, Entities and Components

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 89, 
  "attribute_names": [
    "REASONS_AFFECT_CAMERA_DIRECTLY", 
    "_ArcadeCamera__adjustMinDistForShotPointCalc", 
    "_ArcadeCamera__applyNoiseImpulse", 
    "_ArcadeCamera__calcAimMatrix", 
    "_ArcadeCamera__calcAimOffset", 
    "_ArcadeCamera__calcCurOscillatorAcceleration", 
    "_ArcadeCamera__calcFocalPoint", 
    "_ArcadeCamera__calcRelativeDist", 
    "_ArcadeCamera__calculateInputInertiaMinMax", 
    "_ArcadeCamera__changeZoomState", 
    "_ArcadeCamera__checkNewDistance", 
    "_ArcadeCamera__compareCurrStateSettingsKey", 
    "_ArcadeCamera__getAbsoluteDistRange", 
    "_ArcadeCamera__getVehicleMProv", 
    "_ArcadeCamera__hideCommanderCamHint", 
    "_ArcadeCamera__isSettingsEnabled", 
    "_ArcadeCamera__keepCameraOrientation", 
    "_ArcadeCamera__onRecreateDevice", 
    "_ArcadeCamera__setCamera", 
    "_ArcadeCamera__setCameraAimPoint", 
    "_ArcadeCamera__setCameraPosition", 
    "_ArcadeCamera__setVehicleMProv", 
    "_ArcadeCamera__settingsCache", 
    "_ArcadeCamera__setupCameraProviders", 
    "_ArcadeCamera__setupCameraTransition", 
    "_ArcadeCamera__startInputInertiaTransition", 
    "_ArcadeCamera__update", 
    "_ArcadeCamera__updateAdvancedCollision", 
    "_ArcadeCamera__updateAngles", 
    "_ArcadeCamera__updateCollideAnimator", 
    "_ArcadeCamera__updateLodBiasForTanks", 
    "_ArcadeCamera__updateOscillators", 
    "_DEFAULT_MAX_ACCELERATION_DURATION", 
    "_DYNAMIC_ENABLED", 
    "_FILTER_LENGTH", 
    "_FOCAL_POINT_CHANGE_SPEED", 
    "_FOCAL_POINT_MIN_DIFF", 
    "_MIN_REL_SPEED_ACC_SMOOTHING", 
    "_aimOffset", 
    "_cameraUpdate", 
    "_createCamera", 
    "_getConfigsKey", 
    "_getFovRatio", 
    "_getMouseSensitivitySettingKey", 
    "_handleSettingsChange", 
    "_makeCfg", 
    "_readBaseCfg", 
    "_readConfigs", 
    "_readUserCfg", 
    "_setDynamicCollisions", 
    "_updateCameraSettings", 
    "_updateProperties", 
    "_updateSettingsFromServer", 
    "aimingSystem", 
    "angles", 
    "applyDistantImpulse", 
    "applyImpulse", 
    "camera", 
    "cloneState", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "enableDynamicCamera", 
    "focusOnPos", 
    "getCameraDistance", 
    "getPivotSettings", 
    "getReasonsAffectCameraDirectly", 
    "getTargetMProv", 
    "handleKeyEvent", 
    "inputInertiaTeleport", 
    "isCamInTransition", 
    "isCameraDynamic", 
    "isInArcadeZoomState", 
    "reinitMatrix", 
    "reload", 
    "restartCameraTransition", 
    "setCameraDistance", 
    "setPivotSettings", 
    "setToVehicleDirection", 
    "setUserConfigValue", 
    "setYawPitch", 
    "shiftCamPos", 
    "update", 
    "vehicleMProv", 
    "writeUserPreferences"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.CameraWithSettings", 
    "helpers.CallbackDelayer.CallbackDelayer", 
    "helpers.CallbackDelayer.TimeDeltaMeter"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__adjustMinDistForShotPointCalc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__applyNoiseImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noiseMagnitude)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__calcAimMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__calcAimOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oscillationsZoomMultiplier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__calcCurOscillatorAcceleration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__calcFocalPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shotPoint, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__calcRelativeDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__calculateInputInertiaMinMax

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__changeZoomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eScrollDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__checkNewDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newDistance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__compareCurrStateSettingsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__getAbsoluteDistRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__getVehicleMProv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__hideCommanderCamHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Crew and Skills, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__isSettingsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settingsKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__keepCameraOrientation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Equipment and Consumables, Camera and View, Entities and Components, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__setCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__setCameraAimPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, relativeToVehiclePosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__setCameraPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, relativeToVehiclePosition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__setVehicleMProv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleMProv)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__setupCameraProviders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleMProv)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__setupCameraTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__startInputInertiaTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__updateAdvancedCollision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__updateAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__updateCollideAnimator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Animation, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__updateLodBiasForTanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__updateOscillators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._cameraUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._createCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._getConfigsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._getFovRatio

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._getMouseSensitivitySettingKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Controls and Input, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._handleSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._makeCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._readBaseCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._readConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._readUserCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._setDynamicCollisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._updateCameraSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newDist)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._updateProperties

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._updateSettingsFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.aimingSystem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.angles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.applyDistantImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.applyImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.camera

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.cloneState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.enable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.enableDynamicCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.focusOnPos

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preferredPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.getCameraDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.getPivotSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.getReasonsAffectCameraDirectly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.getTargetMProv

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Events and Handlers, Controls and Input, Camera and View, Entities and Components

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.inputInertiaTeleport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.isCamInTransition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.isCameraDynamic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.isInArcadeZoomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.reinitMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.restartCameraTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.setCameraDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, distance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.setPivotSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, heightAboveBase, focusRadius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.setToVehicleDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.setUserConfigValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.setYawPitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, yaw, pitch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.shiftCamPos

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.vehicleMProv

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.writeUserPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ArcadeCameraState(camDist, zoomSwitcherState)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "camDist", 
    "zoomSwitcherState"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ArcadeCameraState object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ArcadeCameraState object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState.camDist

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Events and Handlers, Camera and View, Client-Server Communication, Entities and Components

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Camera and View, Client-Server Communication, Entities and Components

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Camera and View, Client-Server Communication, Entities and Components

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Camera and View, Client-Server Communication, Entities and Components

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Camera and View, Client-Server Communication, Damage and Destruction

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Camera and View, Client-Server Communication, Entities and Components

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Camera and View, Client-Server Communication, Entities and Components

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraDynamicConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "REASONS_AS_STR", 
    "_CameraDynamicConfig__readReasonProjection", 
    "adjustImpulse", 
    "readImpulsesConfig"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraDynamicConfig._CameraDynamicConfig__readReasonProjection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraDynamicConfig"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraDynamicConfig.adjustImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, impulse, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraDynamicConfig"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraDynamicConfig.readImpulsesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rootDataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraDynamicConfig"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ENABLE_INPUT_ROTATION_INERTIA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.EScrollDir

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "IN", 
    "OUT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "convertDZ"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.EScrollDir._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.EScrollDir"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.EScrollDir.convertDZ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.EScrollDir"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_FovExtended__getActualDefaultVerticalFov", 
    "_FovExtended__instance", 
    "_FovExtended__setEnabled", 
    "_FovExtended__setHorizontalFov", 
    "actualDefaultVerticalFov", 
    "arNormal", 
    "arWide", 
    "calculateVerticalFov", 
    "clampFov", 
    "enabled", 
    "getFovAbsoluteValue", 
    "horizontalFov", 
    "instance", 
    "refreshFov", 
    "resetFov", 
    "setFovByAbsoluteValue", 
    "setFovByMultiplier"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended._FovExtended__getActualDefaultVerticalFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended._FovExtended__setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended._FovExtended__setHorizontalFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.actualDefaultVerticalFov

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.calculateVerticalFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (horizontalFovValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.clampFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (fov)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.getFovAbsoluteValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.horizontalFov

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.instance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.refreshFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.resetFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.setFovByAbsoluteValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.setFovByMultiplier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.GAME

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

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "addVelocity", 
    "evaluateSensitivityKeys", 
    "handleKeyEvent", 
    "reset", 
    "resetKeys", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor.addVelocity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, velocity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor.evaluateSensitivityKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor.handleKeyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, isDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor"
}

**Additional Topics:** Events and Handlers, Controls and Input, Camera and View, Entities and Components

### AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, defaultVelocity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor.resetKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix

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

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.applyPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Entities and Components, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.applyToAxis

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.applyToOrigin

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.applyV4Point

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.applyVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.determinant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.get

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

get(self: Math.Matrix, arg0: int, arg1: int) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.getElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.invert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.invertOrthonormal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.isMirrored

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.lookAt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.orthogonalProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.perspectiveProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.postMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.preMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.roll

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setIdentity

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Camera and View, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setRotateX

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setRotateY

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setRotateYPR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setRotateZ

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setScale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setTranslate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.translation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

MinMax(min, max)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "max", 
    "min"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MinMax object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MinMax object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax.max

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax.min

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.TimeDeltaMeter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "measureDeltaTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.TimeDeltaMeter.measureDeltaTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.TimeDeltaMeter"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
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
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector2) -> Vector2

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector2) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector2, arg0: Vector2) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3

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

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "tuple", 
    "w", 
    "x", 
    "y", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector4, arg0: Vector4) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector4, arg0: Vector4) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector4) -> Vector4

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector4) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector4) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector4, arg0: float) -> Vector4

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector4, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector4, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector4, arg0: Vector4) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector4) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.w

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_NONE_INDEX", 
    "_ZoomStateSwitcher__currentZoomState", 
    "_ZoomStateSwitcher__getState", 
    "_ZoomStateSwitcher__index", 
    "_ZoomStateSwitcher__isEnabledBySettings", 
    "_ZoomStateSwitcher__isIndexValid", 
    "_ZoomStateSwitcher__settings", 
    "_ZoomStateSwitcher__zoomStates", 
    "getCurrentState", 
    "getNextState", 
    "getPrevState", 
    "isEmpty", 
    "loadConfig", 
    "reset", 
    "setCurrentState", 
    "switchToState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher._ZoomStateSwitcher__getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, startIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher._ZoomStateSwitcher__isEnabledBySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher._ZoomStateSwitcher__isIndexValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.getCurrentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.getNextState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.getPrevState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.loadConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.setCurrentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoomState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.switchToState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera._COLLIDE_ANIM_DIST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera._COLLIDE_ANIM_INTERVAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera._DEFAULT_ZOOM_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera._INERTIA_EASING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (start, end, duration)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera._logger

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

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.calcYawPitchDelta

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cfg, curSense, dx, dy)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.createOscillatorFromSection

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.getCameraAsSettingsHolder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingsDataSec)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.readFloat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSec, name, minVal, maxVal, defaultVal)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArcadeCamera.readVec2

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSec, name, minVal, maxVal, defaultVal)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

## Relationships

- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem - **INHERITS** -> BigWorld.IAimingSystem (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.cursorShouldCheckCollisions (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.setPivotSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.setAnglesRange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.setDynamicCollisions (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.setAimingLimits (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.positionAboveVehicleProv (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.getZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.pitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.aimMatrix (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.getThirdPersonShotPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.initAdvancedCollider (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.handleMovement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.setMinDistanceForShotPointCalc (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.adjustDistanceFromFocus (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.yaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.focusOnPos (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.getPivotSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.addVolumeGroup (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.vehicleMProv (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.distanceFromFocus (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.getShotPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.idealMatrix (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.TimeDeltaMeter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.TimeDeltaMeter - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.TimeDeltaMeter.measureDeltaTime (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera - **IMPORTS** -> AvatarInputHandler.cameras (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystemRemote - **INHERITS** -> BigWorld.ArcadeAimingSystem (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystemRemote - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystemRemote.handleMovement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystemRemote - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystemRemote.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.preMultiply (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.perspectiveProjection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.get (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.applyVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setElement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setScale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.applyToAxis (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.postMultiply (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.lookAt (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.invertOrthonormal (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.pitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.translation (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.yaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setRotateY (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setRotateX (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setTranslate (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setRotateZ (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.applyToOrigin (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.orthogonalProjection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.scale (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.applyV4Point (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.getElement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setRotateYPR (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.roll (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.invert (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.determinant (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setZero (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.applyPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.isMirrored (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setIdentity (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera - **IMPORTS** -> GUI (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.distTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.pitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.cross2D (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.scale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.angle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.setVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.yaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.getVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.isZero (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.tuple (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.normalise (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.isReference (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.z (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.list (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.signedAngle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.length (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.y (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.x (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.dot (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.y (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.tuple (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.length (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.normalise (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.distTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.x (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.isReference (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.cross2D (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.getVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.scale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.z (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.setVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.list (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.w (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.dot (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.GAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother._AccelerationSmoother__setMaxAllowedAcc (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother.acceleration (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother.timeLapsed (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother.reset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother.maxAllowedAcceleration (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother.hasChangedDirection (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher._ZoomStateSwitcher__isEnabledBySettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.getNextState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.setCurrentState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.reset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.getCurrentState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher._ZoomStateSwitcher__getState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.getPrevState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.isEmpty (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.loadConfig (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher._ZoomStateSwitcher__isIndexValid (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.switchToState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera - **IMPORTS** -> math_utils (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArcadeCamera - **IMPORTS** -> gui.battle_control.event_dispatcher (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **INHERITS** -> AvatarInputHandler.DynamicCameras.CameraWithSettings (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **INHERITS** -> helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.setPivotSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__calcAimOffset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__isSettingsEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__updateAdvancedCollision (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.isCamInTransition (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__calcCurOscillatorAcceleration (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._setDynamicCollisions (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.create (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__setCameraAimPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.enableDynamicCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.camera (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__startInputInertiaTransition (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._createCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.isCameraDynamic (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__setVehicleMProv (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.getReasonsAffectCameraDirectly (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.shiftCamPos (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.reinitMatrix (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.applyDistantImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__updateOscillators (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__updateLodBiasForTanks (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.angles (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__hideCommanderCamHint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.setCameraDistance (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__setCameraPosition (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__applyNoiseImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__getAbsoluteDistRange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__calcFocalPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.reload (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__updateCollideAnimator (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__calcRelativeDist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._getFovRatio (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__adjustMinDistForShotPointCalc (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__checkNewDistance (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.restartCameraTransition (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__calcAimMatrix (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.writeUserPreferences (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.applyImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._updateProperties (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.focusOnPos (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.getPivotSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.inputInertiaTeleport (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.setToVehicleDirection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.getCameraDistance (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.cloneState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__keepCameraOrientation (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__setupCameraTransition (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.setYawPitch (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__setupCameraProviders (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__calculateInputInertiaMinMax (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__compareCurrStateSettingsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__setCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._updateCameraSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._cameraUpdate (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__changeZoomState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._makeCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__getVehicleMProv (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.vehicleMProv (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.isInArcadeZoomState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.getTargetMProv (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__updateAngles (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.EScrollDir - **INHERITS** -> enum.Enum (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.EScrollDir - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.EScrollDir._member_type_ (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.EScrollDir - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.EScrollDir.convertDZ (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera - **IMPORTS** -> Math (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.resetFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.setFovByMultiplier (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended._FovExtended__setHorizontalFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended._FovExtended__getActualDefaultVerticalFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.actualDefaultVerticalFov (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.clampFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.horizontalFov (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.setFovByAbsoluteValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.enabled (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.instance (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.refreshFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended._FovExtended__setEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.calculateVerticalFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.getFovAbsoluteValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor.reset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor.addVelocity (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor.evaluateSensitivityKeys (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor.resetKeys (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraDynamicConfig - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraDynamicConfig - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraDynamicConfig.readImpulsesConfig (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraDynamicConfig - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraDynamicConfig._CameraDynamicConfig__readReasonProjection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraDynamicConfig - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraDynamicConfig.adjustImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera - **IMPORTS** -> Keys (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArcadeCamera - **IMPORTS** -> AvatarInputHandler.AimingSystems (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getNotifications (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getFilterDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setManualData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getNotificationDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setUIFlag (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getFilterDefaults (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._getValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.completeVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setCounters (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getFavorites (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.clearCache (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getCounters (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setNotifications (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._readSection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getNewbieHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setNewbieHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._readUserSection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.isCleanPC (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getBattleHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getUIFlag (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getFilter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.rebindKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.convert (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setFavorites (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setBattleHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setFilter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getManualData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._setValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.onSettingsChanging (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.clearVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.y (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.tuple (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.length (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.normalise (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.distTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.x (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.angle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.isReference (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.cross2D (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.getVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.scale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.setVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.list (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.signedAngle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.dot (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera - **IMPORTS** -> math (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArcadeCamera - **IMPORTS** -> Settings (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArcadeCamera - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer.delayCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer.stopCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax.min (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax._make (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax.max (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax._replace (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax._asdict (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState._make (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState.camDist (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState._replace (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState._asdict (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState.zoomSwitcherState (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CollisionVolumeGroup - **INHERITS** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CollisionVolumeGroup (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CollisionVolumeGroup - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CollisionVolumeGroup.fromSection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera - **IMPORTS** -> constants (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArcadeCamera - **IMPORTS** -> logging (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings - **INHERITS** -> AvatarInputHandler.cameras.ICamera (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._userCfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._baseCfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings.getUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._reloadConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings.create (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._makeCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._cfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings.getConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._applyMouseSensitivityFromAccount (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraEpic - **INHERITS** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraEpic - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraEpic.reload (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraEpic - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraEpic._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.setSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.fini (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.getVersion (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.setVersion (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.waitForSync (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.settings (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.clear (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.setSectionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.getSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.isSynced (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.getSectionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.init (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.delSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CONTROLS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ImpulseReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArcadeCamera - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CollideAnimatorEasing - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CollideAnimatorEasing - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CollideAnimatorEasing.start (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CollideAnimatorEasing - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CollideAnimatorEasing.stop (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CollideAnimatorEasing - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.CollideAnimatorEasing.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera - **IMPORTS** -> AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia.fovZoomMultiplier (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia.teleport (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia.glide (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia.isGliding (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia.calcWorldPos (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia.endZoomMultiplier (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia.glideFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia.positionDelta (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.OverScrollProtector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.OverScrollProtector - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.OverScrollProtector.reset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.OverScrollProtector - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.OverScrollProtector.start (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.OverScrollProtector - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.OverScrollProtector.isProtecting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.OverScrollProtector - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArcadeCamera.OverScrollProtector.updateOnScroll (Runtime class dictionary)