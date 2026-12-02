# AvatarInputHandler.DynamicCameras.ArtyCamera

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Camera and View
- **Identifier:** REPL://module/AvatarInputHandler.DynamicCameras.ArtyCamera
- **Objects:** 278
- **Updated:** 2026-12-02 10:56:38

## Objects

### AvatarInputHandler.DynamicCameras.ArtyCamera

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/AvatarInputHandler/DynamicCameras/ArtyCamera.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "AccountSettings", 
    "ArtyAimingSystem", 
    "ArtyAimingSystemRemote", 
    "ArtyCamera", 
    "BattleReplay", 
    "BigWorld", 
    "CONTROLS", 
    "CTRL_MODE_NAME", 
    "CallbackDelayer", 
    "CameraDynamicConfig", 
    "CameraSwitcher", 
    "CameraSwitcherCollection", 
    "CameraWithSettings", 
    "GAME", 
    "Hysteresis", 
    "ImpulseReason", 
    "LOG_WARNING", 
    "Matrix", 
    "MatrixProduct", 
    "PositionHysteresis", 
    "SPGAim", 
    "SPGScrollSmoother", 
    "Settings", 
    "SwitchToPlaces", 
    "SwitchTypes", 
    "TRANSITION_DIST_HYSTERESIS", 
    "TimeHysteresis", 
    "Vector2", 
    "Vector3", 
    "_OFFSET_FROM_NEAR_PLANE", 
    "_SEARCH_COLLISION_DEPTH", 
    "absolute_import", 
    "aih_global_binding", 
    "atan2", 
    "cameras", 
    "collideDynamicAndStatic", 
    "copysign", 
    "createOscillatorFromSection", 
    "division", 
    "getCameraAsSettingsHolder", 
    "math_utils", 
    "pi", 
    "readFloat", 
    "readVec2", 
    "slerp", 
    "sqrt"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings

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

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Controls and Input, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "aimMatrix", 
    "aimPoint", 
    "direction", 
    "getDesiredShotPoint", 
    "hitPoint"
  ], 
  "bases": [
    "BigWorld.BaseStrategicAimingSystem"
  ]
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem.aimMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem.aimPoint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem.direction

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem.getDesiredShotPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getDesiredShotPoint(self: BigWorld.ArtyAimingSystem, terrainOnlyCheck: bool = False) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem.hitPoint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystemRemote

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "handleMovement", 
    "overrideCamDist", 
    "update"
  ], 
  "bases": [
    "BigWorld.ArtyAimingSystem"
  ]
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystemRemote.handleMovement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

handleMovement(self: BigWorld.ArtyAimingSystemRemote, arg0: float, arg1: float) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystemRemote"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystemRemote.overrideCamDist

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

overrideCamDist(self: BigWorld.ArtyAimingSystemRemote, arg0: float) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystemRemote"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystemRemote.update

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

update(self: BigWorld.ArtyAimingSystemRemote, arg0: float) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystemRemote"
}

**Additional Topics:** Aiming and Accuracy, BigWorld Engine, Client-Server Communication, Entities and Components

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "_ArtyCamera__aimOffset", 
    "_ArtyCamera__applyNoiseImpulse", 
    "_ArtyCamera__calculateAimOffset", 
    "_ArtyCamera__calculateIdealState", 
    "_ArtyCamera__cameraUpdate", 
    "_ArtyCamera__choosePitchLevel", 
    "_ArtyCamera__enableSwitchers", 
    "_ArtyCamera__getCameraDirection", 
    "_ArtyCamera__getCollisionTestOrigin", 
    "_ArtyCamera__getDesiredCameraDistance", 
    "_ArtyCamera__handleMovement", 
    "_ArtyCamera__interpolateStates", 
    "_ArtyCamera__resolveCollisions", 
    "_ArtyCamera__switchersDistRange", 
    "_ArtyCamera__updateOscillator", 
    "_ArtyCamera__updateTime", 
    "_ArtyCamera__updateTrajectoryDrawer", 
    "_DYNAMIC_ENABLED", 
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
    "getCamDistRange", 
    "getCamTransitionDist", 
    "getCurrentCamDist", 
    "getDistRatio", 
    "isCameraDynamic", 
    "teleport", 
    "update", 
    "writeUserPreferences"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.CameraWithSettings", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__applyNoiseImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, noiseMagnitude)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__calculateAimOffset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aimWorldPos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__calculateIdealState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__cameraUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__choosePitchLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aimPoint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__enableSwitchers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__getCameraDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__getCollisionTestOrigin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aimPoint, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__getDesiredCameraDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__handleMovement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__interpolateStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime, rotation, desiredDistance, collisionDist)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__resolveCollisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aimPoint, distance, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__switchersDistRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__updateOscillator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deltaTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__updateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__updateTrajectoryDrawer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._getConfigsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._getMouseSensitivitySettingKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Controls and Input, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._handleSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._makeCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._readBaseCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._readConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._readUserCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._updateSettingsFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.aimingSystem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Aiming and Accuracy, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.applyDistantImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.applyImpulse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.camera

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.create

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.enable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.enableDynamicCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.getCamDistRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.getCamTransitionDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.getCurrentCamDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.getDistRatio

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.isCameraDynamic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.teleport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pos)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.writeUserPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.CONTROLS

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.CTRL_MODE_NAME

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

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer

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

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Damage and Destruction, Entities and Components

### AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraDynamicConfig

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

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraDynamicConfig._CameraDynamicConfig__readReasonProjection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraDynamicConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraDynamicConfig.adjustImpulse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, impulse, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraDynamicConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraDynamicConfig.readImpulsesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rootDataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraDynamicConfig"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_CameraSwitcher__clearTimeout", 
    "_CameraSwitcher__hasTimeout", 
    "_CameraSwitcher__intervalToSwitch", 
    "_CameraSwitcher__lastDist", 
    "_CameraSwitcher__lastScrollTime", 
    "_CameraSwitcher__setTimeout", 
    "_CameraSwitcher__switchFromDist", 
    "_CameraSwitcher__switchToName", 
    "_CameraSwitcher__switchToPlaceType", 
    "_CameraSwitcher__switchToPos", 
    "_CameraSwitcher__switchType", 
    "_CameraSwitcher__timeoutCallback", 
    "_CameraSwitcher__timeoutTime", 
    "_CameraSwitcher__transitionValue", 
    "_INTERVAL_TO_SWITCH", 
    "_TIMEOUT_TIME", 
    "clear", 
    "getDistLimitationForSwitch", 
    "getSwitchParams", 
    "needToSwitch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher._CameraSwitcher__clearTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher._CameraSwitcher__setTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher._CameraSwitcher__switchFromDist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zValue, dist, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher.getDistLimitationForSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, minValue, maxValue, transitionValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher.getSwitchParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher.needToSwitch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "getDistLimitationForSwitch", 
    "getSwitchParams", 
    "isEnabled", 
    "needToSwitch", 
    "setIsEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection.getDistLimitationForSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, minValue, maxValue, transitionValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection.getSwitchParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection.needToSwitch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection.setIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings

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

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._applyMouseSensitivityFromAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

**Additional Topics:** Controls and Input, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._baseCfg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._cfg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._getConfigsKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._getMouseSensitivitySettingKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

**Additional Topics:** Controls and Input, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._handleSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._makeCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._readBaseCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._readConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSec)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._readUserCfg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._reloadConfigs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._updateSettingsFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._userCfg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings.getConfigValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings.getUserConfigValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings.setUserConfigValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.GAME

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_dist", 
    "check", 
    "threshold", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis._dist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis.threshold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.ImpulseReason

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

### AvatarInputHandler.DynamicCameras.ArtyCamera.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix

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

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.applyPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.applyToAxis

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.applyToOrigin

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.applyV4Point

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.applyVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.determinant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.get

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

get(self: Math.Matrix, arg0: int, arg1: int) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.getElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.invert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.invertOrthonormal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.isMirrored

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.lookAt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.orthogonalProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.perspectiveProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.postMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.preMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.roll

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setIdentity

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, Events and Handlers

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setRotateX

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setRotateY

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setRotateYPR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setRotateZ

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setScale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setTranslate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.translation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.MatrixProduct

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "a", 
    "b"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.MatrixProduct.a

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.MatrixProduct"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.MatrixProduct.b

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.MatrixProduct"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.PositionHysteresis

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_dist"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.PositionHysteresis._dist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.PositionHysteresis"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.SPGAim

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AIM_ENTRANCE_MODE", 
    "AUTO_CHANGE_AIM_MODE", 
    "SHOTS_RESULT_INDICATOR", 
    "SPG_SCALE_WIDGET", 
    "SPG_STRATEGIC_CAM_MODE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother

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

### AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother.getCurrentValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother.moveTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, limits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother.setIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother.setTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, smoothingTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.SwitchToPlaces

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "TO_NEAR_POS", 
    "TO_RELATIVE_POS", 
    "TO_TRANSITION_DIST", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.SwitchToPlaces._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.SwitchToPlaces"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.SwitchTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "FROM_MAX_DIST", 
    "FROM_MIN_DIST", 
    "FROM_TRANSITION_DIST_AS_MAX", 
    "FROM_TRANSITION_DIST_AS_MIN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.SwitchTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.SwitchTypes"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.TRANSITION_DIST_HYSTERESIS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.01

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.TimeHysteresis

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_dist"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.TimeHysteresis._dist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.TimeHysteresis"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector2) -> Vector2

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector2) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector2, arg0: Vector2) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3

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

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera._OFFSET_FROM_NEAR_PLANE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.01

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera._SEARCH_COLLISION_DEPTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.atan2

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

atan2(y, x)

Return the arc tangent (measured in radians) of y/x.
Unlike atan(y/x), the signs of both x and y are considered.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.collideDynamicAndStatic

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.copysign

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

copysign(x, y)

Return x with the sign of y.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.createOscillatorFromSection

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.getCameraAsSettingsHolder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingsDataSec)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.pi

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3.14159265359

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.readFloat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSec, name, minVal, maxVal, defaultVal)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.readVec2

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSec, name, minVal, maxVal, defaultVal)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.slerp

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

slerp(arg0: Matrix, arg1: Matrix, arg2: float) -> Matrix

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

### AvatarInputHandler.DynamicCameras.ArtyCamera.sqrt

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

sqrt(x)

Return the square root of x.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Controls and Input

## Relationships

- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher._CameraSwitcher__clearTimeout (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher.clear (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher.needToSwitch (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher.getDistLimitationForSwitch (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher.getSwitchParams (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher._CameraSwitcher__switchFromDist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher._CameraSwitcher__setTimeout (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera - **IMPORTS** -> AvatarInputHandler.cameras (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.preMultiply (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.perspectiveProjection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.get (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.applyVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setElement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setScale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.applyToAxis (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.postMultiply (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.lookAt (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.invertOrthonormal (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.pitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.translation (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.yaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setRotateY (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setRotateX (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setTranslate (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setRotateZ (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.applyToOrigin (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.orthogonalProjection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.scale (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.applyV4Point (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.getElement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setRotateYPR (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.roll (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.invert (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.determinant (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setZero (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.applyPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.isMirrored (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setIdentity (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.y (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.tuple (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.length (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.normalise (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.distTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.x (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.angle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.isReference (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.cross2D (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.getVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.scale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.setVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.list (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.signedAngle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.dot (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.distTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.pitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.cross2D (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.scale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.angle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.setVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.yaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.getVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.isZero (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.tuple (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.normalise (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.isReference (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.z (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.list (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.signedAngle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.length (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.y (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.x (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.dot (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.GAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera - **IMPORTS** -> math_utils (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystemRemote - **INHERITS** -> BigWorld.ArtyAimingSystem (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystemRemote - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystemRemote.handleMovement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystemRemote - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystemRemote.overrideCamDist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystemRemote - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystemRemote.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraDynamicConfig - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraDynamicConfig - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraDynamicConfig.readImpulsesConfig (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraDynamicConfig - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraDynamicConfig._CameraDynamicConfig__readReasonProjection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraDynamicConfig - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraDynamicConfig.adjustImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis.threshold (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis.check (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis._dist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.SPGAim - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getNotifications (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getFilterDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setManualData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getNotificationDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setUIFlag (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getFilterDefaults (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._getValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.completeVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setCounters (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getFavorites (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.clearCache (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getCounters (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setNotifications (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._readSection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getNewbieHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setNewbieHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._readUserSection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.isCleanPC (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getBattleHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getUIFlag (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getFilter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.rebindKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.convert (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setFavorites (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setBattleHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setFilter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getManualData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._setValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.onSettingsChanging (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.clearVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **INHERITS** -> AvatarInputHandler.DynamicCameras.CameraWithSettings (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.getDistRatio (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__getDesiredCameraDistance (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__handleMovement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.writeUserPreferences (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.applyImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.teleport (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__updateOscillator (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.getCamTransitionDist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.create (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.enableDynamicCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__getCameraDirection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__getCollisionTestOrigin (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__updateTrajectoryDrawer (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.isCameraDynamic (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__calculateIdealState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__applyNoiseImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__resolveCollisions (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.applyDistantImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__switchersDistRange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__calculateAimOffset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.getCamDistRange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__interpolateStates (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.getCurrentCamDist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__enableSwitchers (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__updateTime (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._makeCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__choosePitchLevel (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__cameraUpdate (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.camera (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings - **INHERITS** -> AvatarInputHandler.cameras.ICamera (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._userCfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._baseCfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings.getUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._reloadConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings.create (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._makeCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._cfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings.getConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._applyMouseSensitivityFromAccount (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArtyCamera - **IMPORTS** -> Settings (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArtyCamera - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArtyCamera.SwitchTypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.SwitchTypes - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.SwitchTypes._member_type_ (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection.clear (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection.setIsEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection.getDistLimitationForSwitch (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection.getSwitchParams (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection.needToSwitch (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection.isEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.SwitchToPlaces - **INHERITS** -> enum.Enum (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.SwitchToPlaces - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.SwitchToPlaces._member_type_ (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.TimeHysteresis - **INHERITS** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.TimeHysteresis - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.TimeHysteresis._dist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer.delayCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer.stopCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother.moveTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother.stop (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother.start (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother.setTime (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother.setIsEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother.getCurrentValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CONTROLS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ImpulseReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.MatrixProduct - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.MatrixProduct - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.MatrixProduct.a (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.MatrixProduct - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.MatrixProduct.b (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem - **INHERITS** -> BigWorld.BaseStrategicAimingSystem (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem.hitPoint (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem.aimMatrix (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem.aimPoint (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem - **DECLARES_PROPERTY** -> AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem.direction (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera - **IMPORTS** -> AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArtyCamera.PositionHysteresis - **INHERITS** -> AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.PositionHysteresis - **DECLARES_METHOD** -> AvatarInputHandler.DynamicCameras.ArtyCamera.PositionHysteresis._dist (Runtime class dictionary)