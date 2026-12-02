# AvatarInputHandler.DynamicCameras.SniperCamera

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Aiming and Accuracy
- **Identifier:** REPL://module/AvatarInputHandler.DynamicCameras.SniperCamera
- **Objects:** 280
- **Updated:** 2026-12-02 10:56:38

## Objects

### AvatarInputHandler.DynamicCameras.SniperCamera

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "AccelerationSmoother", 
    "AccountSettings", 
    "AimingSystems", 
    "BattleReplay", 
    "BigWorld", 
    "CONTROLS", 
    "CallbackDataNames", 
    "CallbackDelayer", 
    "CameraDynamicConfig", 
    "CameraWithSettings", 
    "FovExtended", 
    "GUI", 
    "ImpulseReason", 
    "LOG_DEBUG", 
    "LOG_WARNING", 
    "Matrix", 
    "Settings", 
    "SniperAimingSystem", 
    "SniperAimingSystemRemote", 
    "SniperCamera", 
    "Vector2", 
    "Vector3", 
    "_logger", 
    "absolute_import", 
    "aih_global_binding", 
    "calcYawPitchDelta", 
    "cameras", 
    "constants", 
    "createCrosshairMatrix", 
    "createOscillatorFromSection", 
    "division", 
    "getCameraAsSettingsHolder", 
    "logging", 
    "math", 
    "math_utils", 
    "range", 
    "readFloat", 
    "readVec3"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother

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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother._AccelerationSmoother__setMaxAllowedAcc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother.acceleration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother.hasChangedDirection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother.maxAllowedAcceleration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother.timeLapsed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings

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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Camera and View, Entities and Components

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Camera and View, Entities and Components

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Battle Logic, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Battle Logic, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Controls and Input, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Battle Logic, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Battle Logic, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.CONTROLS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BACK_DRAFT_INVERSION", 
    "KEYBOARD", 
    "KEYBOARD_IMPORTANT_BINDS", 
    "MOUSE_ARCADE_SENS", 
    "MOUSE_ASSIST_AIM_SENS", 
    "MOUSE_FREECAM_SENS", 
    "MOUSE_HORZ_INVERSION", 
    "MOUSE_SNIPER_SENS", 
    "MOUSE_STRATEGIC_SENS", 
    "MOUSE_VERT_INVERSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDataNames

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

**Additional Topics:** Events and Handlers, Camera and View, Client-Server Communication, Entities and Components

### AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer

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

### AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Camera and View, Client-Server Communication, Entities and Components

### AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Camera and View, Client-Server Communication, Entities and Components

### AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Camera and View, Client-Server Communication, Entities and Components

### AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Camera and View, Client-Server Communication, Damage and Destruction

### AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Camera and View, Client-Server Communication, Entities and Components

### AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Camera and View, Client-Server Communication, Entities and Components

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraDynamicConfig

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

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraDynamicConfig._CameraDynamicConfig__readReasonProjection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraDynamicConfig"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraDynamicConfig.adjustImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, impulse, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraDynamicConfig"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraDynamicConfig.readImpulsesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rootDataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraDynamicConfig"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_CameraWithSettings__baseConfigs", 
    "_CameraWithSettings__configs", 
    "_CameraWithSettings__userConfigs", 
    "_applyMouseSensitivityFromAccount", 
    "_baseCfg", 
    "_cfg", 
    "_getConfigsKey", 
    "_getMouseSensitivitySettingKey", 
    "_handleSettingsChange", 
    "_makeCfg", 
    "_readBaseCfg", 
    "_readConfigs", 
    "_readUserCfg", 
    "_reloadConfigs", 
    "_updateSettingsFromServer", 
    "_userCfg", 
    "create", 
    "destroy", 
    "getConfigValue", 
    "getUserConfigValue", 
    "setUserConfigValue", 
    "settingsCore"
  ], 
  "bases": [
    "AvatarInputHandler.cameras.ICamera"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._applyMouseSensitivityFromAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings"
}

**Additional Topics:** Controls and Input, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._baseCfg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._cfg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._getConfigsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings"
}

**Additional Topics:** Resources and Configuration, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._getMouseSensitivitySettingKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings"
}

**Additional Topics:** Controls and Input, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._handleSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._makeCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._readBaseCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._readConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings"
}

**Additional Topics:** Resources and Configuration, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._readUserCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._reloadConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings"
}

**Additional Topics:** Resources and Configuration, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._updateSettingsFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings"
}

**Additional Topics:** Camera and View, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._userCfg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings"
}

**Additional Topics:** Camera and View, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings.getConfigValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings"
}

**Additional Topics:** Resources and Configuration, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings.getUserConfigValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings"
}

**Additional Topics:** Resources and Configuration, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings.setUserConfigValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings"
}

**Additional Topics:** Resources and Configuration, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended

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

### AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended._FovExtended__getActualDefaultVerticalFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended._FovExtended__setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended._FovExtended__setHorizontalFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.actualDefaultVerticalFov

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.calculateVerticalFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (horizontalFovValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.clampFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (fov)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.getFovAbsoluteValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.horizontalFov

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.instance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.refreshFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.resetFov

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.setFovByAbsoluteValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.setFovByMultiplier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.ImpulseReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "COLLISION", 
    "HE_EXPLOSION", 
    "ME_HIT", 
    "MY_SHOT", 
    "OTHER_SHOT", 
    "PROJECTILE_HIT", 
    "SPLASH", 
    "VEHICLE_EXPLOSION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix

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

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.applyPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Entities and Components, Camera and View, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.applyToAxis

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.applyToOrigin

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.applyV4Point

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.applyVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.determinant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.get

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

get(self: Math.Matrix, arg0: int, arg1: int) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.getElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.invert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.invertOrthonormal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.isMirrored

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.lookAt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.orthogonalProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.perspectiveProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.postMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.preMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.roll

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setIdentity

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Camera and View, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setRotateX

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setRotateY

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setRotateYPR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setRotateZ

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setScale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setTranslate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.translation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "destroy", 
    "disable", 
    "enable", 
    "enableAutoRotation", 
    "enableHorizontalStabilizerRuntime", 
    "focusOnPos", 
    "forceFullStabilization", 
    "getDesiredShotPoint", 
    "getHullLockSetting", 
    "getShotPoint", 
    "getStabilizerSettings", 
    "getZoom", 
    "gunPitch", 
    "handleMovement", 
    "hullLockSetting", 
    "onSiegeStateChanged", 
    "overrideZoom", 
    "resetIdealDirection", 
    "setHullLockSetting", 
    "setStabilizerSettings", 
    "turretYaw", 
    "update"
  ], 
  "bases": [
    "BigWorld.IAimingSystem"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.destroy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

destroy(self: BigWorld.SniperAimingSystem) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem"
}

**Additional Topics:** BigWorld Engine, Camera and View, Damage and Destruction, Entities and Components

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.disable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

disable(self: BigWorld.SniperAimingSystem) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem"
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.enable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

enable(self: BigWorld.SniperAimingSystem, target: Vector3, cb: BW::ScriptObject = None) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem"
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.enableAutoRotation

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

enableAutoRotation(self: BigWorld.SniperAimingSystem, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem"
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.enableHorizontalStabilizerRuntime

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

enableHorizontalStabilizerRuntime(self: BigWorld.SniperAimingSystem, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem"
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.focusOnPos

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

focusOnPos(self: BigWorld.SniperAimingSystem, arg0: Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem"
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.forceFullStabilization

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

forceFullStabilization(self: BigWorld.SniperAimingSystem, arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem"
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.getDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getDesiredShotPoint(self: BigWorld.SniperAimingSystem) -> Optional[Vector3]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem"
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.getHullLockSetting

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getHullLockSetting() -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.getShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getShotPoint(self: BigWorld.SniperAimingSystem) -> Optional[Vector3]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem"
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.getStabilizerSettings

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getStabilizerSettings() -> Tuple[bool, bool]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.getZoom

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getZoom(self: BigWorld.SniperAimingSystem) -> Optional[float]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.gunPitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.handleMovement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

handleMovement(self: BigWorld.SniperAimingSystem, arg0: float, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem"
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.onSiegeStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

onSiegeStateChanged(self: BigWorld.SniperAimingSystem, arg0: int) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem"
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.overrideZoom

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

overrideZoom(self: BigWorld.SniperAimingSystem, arg0: float) -> Optional[float]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.resetIdealDirection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

resetIdealDirection(self: BigWorld.SniperAimingSystem) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem"
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.setHullLockSetting

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setHullLockSetting(arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.setStabilizerSettings

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setStabilizerSettings(arg0: bool, arg1: bool) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.turretYaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.update

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

update(self: BigWorld.SniperAimingSystem, arg0: float) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem"
}

**Additional Topics:** BigWorld Engine, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "disable", 
    "enable", 
    "handleMovement", 
    "overrideZoom", 
    "update"
  ], 
  "bases": [
    "BigWorld.SniperAimingSystem"
  ]
}

**Additional Topics:** Camera and View, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote.disable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

disable(self: BigWorld.SniperAimingSystemRemote) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote"
}

**Additional Topics:** BigWorld Engine, Camera and View, Client-Server Communication, Entities and Components

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote.enable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

enable(self: BigWorld.SniperAimingSystemRemote, arg0: Vector3, arg1: BW::ScriptObject) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote"
}

**Additional Topics:** BigWorld Engine, Camera and View, Client-Server Communication, Entities and Components

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote.handleMovement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

handleMovement(self: BigWorld.SniperAimingSystemRemote, arg0: float, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote"
}

**Additional Topics:** BigWorld Engine, Camera and View, Client-Server Communication, Entities and Components

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote.overrideZoom

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

overrideZoom(self: BigWorld.SniperAimingSystemRemote, arg0: float) -> Optional[float]

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote.update

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

update(self: BigWorld.SniperAimingSystemRemote, arg0: float) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote"
}

**Additional Topics:** BigWorld Engine, Camera and View, Client-Server Communication, Entities and Components

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "_DEFAULT_CLIP_PLANE_SCALE", 
    "_DEFAULT_FOV", 
    "_DEFAULT_MAX_ACCELERATION_DURATION", 
    "_DYNAMIC_ENABLED", 
    "_FILTER_LENGTH", 
    "_MIN_REL_SPEED_ACC_SMOOTHING", 
    "_SNIPER_ZOOM_LEVEL", 
    "_SniperCamera__aimOffset", 
    "_SniperCamera__applyNoiseImpulse", 
    "_SniperCamera__applySerializedZoom", 
    "_SniperCamera__applyZoom", 
    "_SniperCamera__calcAimOffset", 
    "_SniperCamera__calcCurOscillatorAcceleration", 
    "_SniperCamera__cameraUpdate", 
    "_SniperCamera__getZooms", 
    "_SniperCamera__isPositionUnderwater", 
    "_SniperCamera__rotateAndZoom", 
    "_SniperCamera__setupCamera", 
    "_SniperCamera__setupZoom", 
    "_SniperCamera__showVehicle", 
    "_SniperCamera__updateCrosshairMatrix", 
    "_SniperCamera__updateOscillators", 
    "_SniperCamera__updateZoom", 
    "_SniperCamera__waitVehicle", 
    "_SniperCamera__zoomFactor", 
    "_aimingSystemClass", 
    "_getConfigsKey", 
    "_getMouseSensitivitySettingKey", 
    "_handleSettingsChange", 
    "_makeCfg", 
    "_readBaseCfg", 
    "_readConfigs", 
    "_readUserCfg", 
    "_updateSettingsFromServer", 
    "aimingSystem", 
    "applyDistantImpulse", 
    "applyImpulse", 
    "camera", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "enableDynamicCamera", 
    "isCameraDynamic", 
    "onRecreateDevice", 
    "reload", 
    "setMaxZoom", 
    "setSniperZoomSettings", 
    "update", 
    "writeUserPreferences"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.CameraWithSettings", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__applyNoiseImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noiseMagnitude)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__applySerializedZoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoomFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__applyZoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoomFactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__calcAimOffset

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__calcCurOscillatorAcceleration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__cameraUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__getZooms

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__isPositionUnderwater

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__rotateAndZoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__setupCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__setupZoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dz)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__showVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__updateCrosshairMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__updateOscillators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__updateZoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__waitVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._aimingSystemClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._getConfigsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._getMouseSensitivitySettingKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Controls and Input, Camera and View, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._handleSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._makeCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._readBaseCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._readConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._readUserCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._updateSettingsFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.aimingSystem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.applyDistantImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.applyImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.camera

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Damage and Destruction, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetPos, saveZoom)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.enableDynamicCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.isCameraDynamic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.onRecreateDevice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Equipment and Consumables, Camera and View, Entities and Components, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.setMaxZoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.setSniperZoomSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.writeUserPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2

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

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector2) -> Vector2

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector2) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector2, arg0: Vector2) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3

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

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera._logger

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

### AvatarInputHandler.DynamicCameras.SniperCamera.calcYawPitchDelta

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cfg, curSense, dx, dy)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.createCrosshairMatrix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (offsetFromNearPlane)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.createOscillatorFromSection

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.getCameraAsSettingsHolder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingsDataSec)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.range"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.range"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.range"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.range"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.range"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.range"
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.readFloat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSec, name, minVal, maxVal, defaultVal)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.SniperCamera.readVec3

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSec, name, minVal, maxVal, defaultVal)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, Entities and Components, Equipment and Consumables, Events and Handlers

## Relationships

- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.distTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.pitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.cross2D (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.scale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.angle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.setVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.yaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.getVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.isZero (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.tuple (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.normalise (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.isReference (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.z (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.list (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.signedAngle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.length (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.y (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.x (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.dot (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.preMultiply (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.perspectiveProjection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.get (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.applyVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setElement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setScale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.applyToAxis (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.postMultiply (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.lookAt (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.invertOrthonormal (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.pitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.translation (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.yaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setRotateY (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setRotateX (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setTranslate (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setRotateZ (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.applyToOrigin (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.orthogonalProjection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.scale (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.applyV4Point (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.getElement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setRotateYPR (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.roll (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.invert (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.determinant (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setZero (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.applyPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.isMirrored (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setIdentity (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera - **IMPORTS** -> Settings (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem - **INHERITS** -> BigWorld.IAimingSystem (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.gunPitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.resetIdealDirection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.getHullLockSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.focusOnPos (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.getZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.handleMovement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.overrideZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.setHullLockSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.enableHorizontalStabilizerRuntime (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.enableAutoRotation (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.getStabilizerSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.getShotPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.forceFullStabilization (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.turretYaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.setStabilizerSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera - **IMPORTS** -> GUI (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.SniperCamera - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer.delayCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer.stopCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother._AccelerationSmoother__setMaxAllowedAcc (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother.acceleration (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother.timeLapsed (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother.reset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother.maxAllowedAcceleration (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother.hasChangedDirection (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.y (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.tuple (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.length (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.normalise (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.distTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.x (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.angle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.isReference (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.cross2D (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.getVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.scale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.setVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.list (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.signedAngle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.dot (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDataNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera - **IMPORTS** -> constants (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote - **INHERITS** -> BigWorld.SniperAimingSystem (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote.overrideZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote.handleMovement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera - **IMPORTS** -> logging (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraDynamicConfig - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraDynamicConfig - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.CameraDynamicConfig.readImpulsesConfig (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraDynamicConfig - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.CameraDynamicConfig._CameraDynamicConfig__readReasonProjection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraDynamicConfig - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.CameraDynamicConfig.adjustImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CONTROLS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera - **IMPORTS** -> AvatarInputHandler.cameras (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.SniperCamera - **IMPORTS** -> math_utils (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.SniperCamera.ImpulseReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera - **IMPORTS** -> AvatarInputHandler.AimingSystems (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.SniperCamera.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera.range - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.range.count (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.range - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.range.index (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.range - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.range.stop (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.range - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.range.start (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.range - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.range.step (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.range - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.range._newrange__getitem_slice (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.resetFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.setFovByMultiplier (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended._FovExtended__setHorizontalFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended._FovExtended__getActualDefaultVerticalFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.actualDefaultVerticalFov (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.clampFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.horizontalFov (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.setFovByAbsoluteValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.enabled (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.instance (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.refreshFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended._FovExtended__setEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.calculateVerticalFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.getFovAbsoluteValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera - **IMPORTS** -> math (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.SniperCamera - **IMPORTS** -> AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getNotifications (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getFilterDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setManualData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getNotificationDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setUIFlag (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getFilterDefaults (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._getValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.completeVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setCounters (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getFavorites (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.clearCache (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getCounters (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setNotifications (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._readSection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getNewbieHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setNewbieHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._readUserSection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.isCleanPC (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getBattleHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getUIFlag (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getFilter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.rebindKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.convert (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setFavorites (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setBattleHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setFilter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getManualData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._setValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.onSettingsChanging (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.clearVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **INHERITS** -> AvatarInputHandler.DynamicCameras.CameraWithSettings (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.writeUserPreferences (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__setupCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.setMaxZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.applyImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__waitVehicle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__isPositionUnderwater (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.setSniperZoomSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._makeCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.create (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__setupZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.enableDynamicCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.camera (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.isCameraDynamic (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__rotateAndZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__updateCrosshairMatrix (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.applyDistantImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__applyNoiseImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__applySerializedZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__cameraUpdate (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__calcCurOscillatorAcceleration (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__getZooms (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__applyZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__calcAimOffset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__updateOscillators (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__showVehicle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._aimingSystemClass (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.reload (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__updateZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings - **INHERITS** -> AvatarInputHandler.cameras.ICamera (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._userCfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._baseCfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings.getUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._reloadConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings.create (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._makeCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._cfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings.getConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._applyMouseSensitivityFromAccount (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera - **IMPORTS** -> BigWorld (Runtime module namespace reference)