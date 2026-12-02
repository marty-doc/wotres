# AvatarInputHandler.DynamicCameras

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Camera and View
- **Identifier:** REPL://module/AvatarInputHandler.DynamicCameras
- **Objects:** 199
- **Updated:** 2026-12-02 10:56:38

## Objects

### AvatarInputHandler.DynamicCameras

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/DynamicCameras/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "AccelerationSmoother", 
    "AccountSettings", 
    "ArcadeCamera", 
    "ArtyCamera", 
    "BigWorld", 
    "CameraDynamicConfig", 
    "CameraWithSettings", 
    "DualGunCamera", 
    "ICamera", 
    "ISettingsCore", 
    "ImpulseReason", 
    "Math", 
    "Matrix", 
    "SPGScrollSmoother", 
    "SniperCamera", 
    "StrategicCamera", 
    "Vector3", 
    "absolute_import", 
    "arcade_camera_helper", 
    "calcYawPitchDelta", 
    "camera_switcher", 
    "createCrosshairMatrix", 
    "createOscillatorFromSection", 
    "defaultdict", 
    "dependency", 
    "free_camera", 
    "kill_cam_camera", 
    "math", 
    "math_utils", 
    "prebattle_highlights_camera", 
    "readFloat", 
    "readVec3", 
    "twin_gun_camera", 
    "viewitems"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccelerationSmoother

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccelerationSmoother._AccelerationSmoother__setMaxAllowedAcc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccelerationSmoother"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccelerationSmoother.acceleration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.AccelerationSmoother"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccelerationSmoother.hasChangedDirection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.AccelerationSmoother"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccelerationSmoother.maxAllowedAcceleration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.AccelerationSmoother"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccelerationSmoother.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccelerationSmoother"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccelerationSmoother.timeLapsed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.AccelerationSmoother"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccelerationSmoother.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccelerationSmoother"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.DynamicCameras.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.DynamicCameras.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Controls and Input, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.DynamicCameras.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.CameraDynamicConfig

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.CameraDynamicConfig._CameraDynamicConfig__readReasonProjection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraDynamicConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.CameraDynamicConfig.adjustImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, impulse, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraDynamicConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.CameraDynamicConfig.readImpulsesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rootDataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraDynamicConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.CameraWithSettings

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.CameraWithSettings._applyMouseSensitivityFromAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

**Additional Topics:** Controls and Input, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.CameraWithSettings._baseCfg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.CameraWithSettings._cfg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.CameraWithSettings._getConfigsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.CameraWithSettings._getMouseSensitivitySettingKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

**Additional Topics:** Controls and Input, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.CameraWithSettings._handleSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.CameraWithSettings._makeCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.CameraWithSettings._readBaseCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.CameraWithSettings._readConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.CameraWithSettings._readUserCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.CameraWithSettings._reloadConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.CameraWithSettings._updateSettingsFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.CameraWithSettings._userCfg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.CameraWithSettings.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.CameraWithSettings.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.CameraWithSettings.getConfigValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.CameraWithSettings.getUserConfigValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.CameraWithSettings.setUserConfigValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ICamera

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "applyDistantImpulse", 
    "applyImpulse", 
    "autoUpdate", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "getConfigValue", 
    "getReasonsAffectCameraDirectly", 
    "getUserConfigValue", 
    "setUserConfigValue", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ICamera.applyDistantImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ICamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ICamera.applyImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ICamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ICamera.autoUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ICamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ICamera.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ICamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ICamera.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ICamera"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ICamera.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ICamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ICamera.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ICamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ICamera.getConfigValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ICamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ICamera.getReasonsAffectCameraDirectly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ICamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ICamera.getUserConfigValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ICamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ICamera.setUserConfigValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ICamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ICamera.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dx, dy, dz, updatedByKeyboard)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ICamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ISettingsCore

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.DynamicCameras.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ImpulseReason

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Matrix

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Matrix.applyPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.DynamicCameras.Matrix.applyToAxis

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Matrix.applyToOrigin

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Matrix.applyV4Point

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Matrix.applyVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Matrix.determinant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Matrix.get

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

get(self: Math.Matrix, arg0: int, arg1: int) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Matrix.getElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Matrix.invert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Matrix.invertOrthonormal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Matrix.isMirrored

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Matrix.lookAt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.DynamicCameras.Matrix.orthogonalProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Matrix.perspectiveProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Matrix.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Matrix.postMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Matrix.preMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Matrix.roll

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Matrix.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Matrix.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Matrix.setElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Matrix.setIdentity

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.Matrix.setRotateX

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Matrix.setRotateY

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Matrix.setRotateYPR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Matrix.setRotateZ

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Matrix.setScale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Matrix.setTranslate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Matrix.setZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Matrix.translation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Matrix.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.SPGScrollSmoother

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_SPGScrollSmoother__easing", 
    "_SPGScrollSmoother__isEnabled", 
    "_SPGScrollSmoother__isStarted", 
    "_SPGScrollSmoother__smoothingTime", 
    "_SPGScrollSmoother__targetValue", 
    "getCurrentValue", 
    "moveTo", 
    "setIsEnabled", 
    "setTime", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.SPGScrollSmoother.getCurrentValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SPGScrollSmoother"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.SPGScrollSmoother.moveTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, limits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SPGScrollSmoother"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.SPGScrollSmoother.setIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SPGScrollSmoother"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.SPGScrollSmoother.setTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, smoothingTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SPGScrollSmoother"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.SPGScrollSmoother.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SPGScrollSmoother"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.SPGScrollSmoother.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SPGScrollSmoother"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.SPGScrollSmoother.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.SPGScrollSmoother"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Vector3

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.calcYawPitchDelta

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cfg, curSense, dx, dy)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.createCrosshairMatrix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (offsetFromNearPlane)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.createOscillatorFromSection

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.defaultdict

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

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.defaultdict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.readFloat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSec, name, minVal, maxVal, defaultVal)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.readVec3

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSec, name, minVal, maxVal, defaultVal)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- AvatarInputHandler.DynamicCameras.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.defaultdict - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.defaultdict.copy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras - **IMPORTS** -> AvatarInputHandler.DynamicCameras.StrategicCamera (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.Matrix - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Matrix.preMultiply (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Matrix.perspectiveProjection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Matrix.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Matrix.get (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Matrix.applyVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Matrix.setElement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Matrix.setScale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Matrix.applyToAxis (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Matrix.postMultiply (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Matrix.lookAt (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Matrix.invertOrthonormal (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.Matrix.pitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.Matrix.translation (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.Matrix.yaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Matrix.setRotateY (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Matrix.setRotateX (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Matrix.setTranslate (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Matrix.setRotateZ (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Matrix.applyToOrigin (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Matrix.orthogonalProjection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.Matrix.scale (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Matrix.applyV4Point (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Matrix.getElement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Matrix.setRotateYPR (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.Matrix.roll (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Matrix.invert (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.Matrix.determinant (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Matrix.setZero (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Matrix.applyPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.Matrix.isMirrored (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Matrix.setIdentity (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras - **IMPORTS** -> AvatarInputHandler.DynamicCameras.kill_cam_camera (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Vector3.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Vector3.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Vector3.distTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.Vector3.pitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Vector3.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Vector3.cross2D (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Vector3.scale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Vector3.angle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Vector3.setVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.Vector3.yaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Vector3.getVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Vector3.isZero (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.Vector3.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Vector3.tuple (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Vector3.normalise (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Vector3.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.Vector3.isReference (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.Vector3.z (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Vector3.list (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Vector3.signedAngle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Vector3.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.Vector3.length (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.Vector3.y (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.Vector3.x (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.Vector3.dot (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras - **IMPORTS** -> AvatarInputHandler.DynamicCameras.DualGunCamera (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras - **IMPORTS** -> AvatarInputHandler.DynamicCameras.ArcadeCamera (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.SPGScrollSmoother - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SPGScrollSmoother - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SPGScrollSmoother.moveTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SPGScrollSmoother - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SPGScrollSmoother.stop (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SPGScrollSmoother - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SPGScrollSmoother.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SPGScrollSmoother - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SPGScrollSmoother.start (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SPGScrollSmoother - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SPGScrollSmoother.setTime (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SPGScrollSmoother - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SPGScrollSmoother.setIsEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SPGScrollSmoother - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.SPGScrollSmoother.getCurrentValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccelerationSmoother - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.AccelerationSmoother - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccelerationSmoother._AccelerationSmoother__setMaxAllowedAcc (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccelerationSmoother - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.AccelerationSmoother.acceleration (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.AccelerationSmoother - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.AccelerationSmoother.timeLapsed (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.AccelerationSmoother - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccelerationSmoother.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccelerationSmoother - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccelerationSmoother.reset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccelerationSmoother - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.AccelerationSmoother.maxAllowedAcceleration (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.AccelerationSmoother - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.AccelerationSmoother.hasChangedDirection (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras - **IMPORTS** -> AvatarInputHandler.DynamicCameras.prebattle_highlights_camera (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras - **IMPORTS** -> AvatarInputHandler.DynamicCameras.camera_switcher (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras - **IMPORTS** -> AvatarInputHandler.DynamicCameras.free_camera (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras - **IMPORTS** -> AvatarInputHandler.DynamicCameras.twin_gun_camera (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.CameraDynamicConfig - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.CameraDynamicConfig - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.CameraDynamicConfig.readImpulsesConfig (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraDynamicConfig - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.CameraDynamicConfig._CameraDynamicConfig__readReasonProjection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraDynamicConfig - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.CameraDynamicConfig.adjustImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ISettingsCore.clearStorages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ISettingsCore.isReady (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ISettingsCore.revertSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ISettingsCore.applySetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ISettingsCore.fini (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ISettingsCore.applyStorages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ISettingsCore.interfaceScale (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ISettingsCore.packSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ISettingsCore.isSettingChanged (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ISettingsCore.clear (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ISettingsCore.serverSettings (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ISettingsCore.init (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ISettingsCore.previewSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ISettingsCore.getSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ISettingsCore.getApplyMethod (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ISettingsCore.storages (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ISettingsCore - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ISettingsCore.options (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ISettingsCore.applySettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ISettingsCore.confirmChanges (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras - **IMPORTS** -> AvatarInputHandler.DynamicCameras.arcade_camera_helper (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras - **IMPORTS** -> AvatarInputHandler.DynamicCameras.SniperCamera (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.CameraWithSettings - **INHERITS** -> AvatarInputHandler.cameras.ICamera (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.CameraWithSettings._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.CameraWithSettings._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.CameraWithSettings._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.CameraWithSettings._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraWithSettings - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.CameraWithSettings._userCfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.CameraWithSettings - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.CameraWithSettings._baseCfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.CameraWithSettings.getUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.CameraWithSettings.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.CameraWithSettings._reloadConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.CameraWithSettings._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.CameraWithSettings.create (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.CameraWithSettings._makeCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.CameraWithSettings._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraWithSettings - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.CameraWithSettings._cfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.CameraWithSettings.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.CameraWithSettings.getConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.CameraWithSettings._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.CameraWithSettings._applyMouseSensitivityFromAccount (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras - **IMPORTS** -> Math (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras - **IMPORTS** -> math_utils (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ImpulseReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ICamera - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ICamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ICamera.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ICamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ICamera.getReasonsAffectCameraDirectly (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ICamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ICamera.create (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ICamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ICamera.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ICamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ICamera.applyDistantImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ICamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ICamera.autoUpdate (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ICamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ICamera.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ICamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ICamera.getUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ICamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ICamera.applyImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ICamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ICamera.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ICamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ICamera.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ICamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ICamera.getConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras - **IMPORTS** -> math (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.getNotifications (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.getFilterDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.setManualData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.getNotificationDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.setUIFlag (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.getFilterDefaults (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings._getValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.completeVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.setCounters (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.getFavorites (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.clearCache (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.getCounters (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.setNotifications (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings._readSection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.getNewbieHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.setNewbieHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings._readUserSection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.isCleanPC (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.getBattleHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.getUIFlag (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.getFilter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.setSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.rebindKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.convert (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.getSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.setFavorites (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.getSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.setBattleHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.setFilter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.getManualData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings._setValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.onSettingsChanging (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.clearVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.AccountSettings.setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras - **IMPORTS** -> AvatarInputHandler.DynamicCameras.ArtyCamera (Runtime module namespace reference)